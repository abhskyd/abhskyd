import json
from pathlib import Path
import re
import sys
from datetime import date, timedelta
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

sys.path.insert(0, "scripts")
import source
import build


def response(full=True, activity=True):
    end = date(2026, 10, 2)
    days = [
        dict(
            date=str(end - timedelta(days=i)),
            contributionCount=i % 8 if activity else 0,
        )
        for i in range(365)
    ]
    cal = dict(
        totalContributions=sum(d["contributionCount"] for d in days),
        weeks=[dict(contributionDays=days if full else days[:-1])],
    )
    c = dict(
        contributionCalendar=cal,
        totalIssueContributions=2,
        totalCommitContributions=13,
        totalPullRequestReviewContributions=4,
        restrictedContributionsCount=0,
    )

    def api(path, body=None):
        if path == "graphql":
            return dict(
                data=dict(user=dict(login=source.LOGIN, contributionsCollection=c))
            )
        if path.startswith("search/issues"):
            return dict(total_count=7, incomplete_results=False)
        assert path.startswith("users/abhskyd/repos?")

        def repo(name):
            return dict(
                private=False,
                owner={"login": "abhskyd"},
                name=name,
                language="Rust",
                stargazers_count=2,
                fork=False,
                archived=False,
                pushed_at=str(end),
            )

        if path.endswith("page=1"):
            return [repo(str(i)) for i in range(98)] + [
                repo("finder"),
                dict(repo("hidden"), private=True),
            ]
        return [repo("homebrew-tap")]

    return source.fetch(end, api)


class TestNexus(unittest.TestCase):
    def test_git_history(self):
        d = source.summarize(source.local())
        self.assertEqual(d["days"], {"2026-10-01": 3, "2026-10-02": 13})
        self.assertEqual(len(d["towers"]), 16)
        self.assertEqual(sum(d["series"]), 16)
        self.assertEqual(max(d["series"]), 4)
        self.assertEqual(sum(v["value"] for v in d["languages"]), 258057)
        self.assertIsNone(d["stars"])

    def test_private_filter_and_pagination(self):
        raw = response()
        self.assertNotIn("hidden", json.dumps(raw))
        d = source.summarize(raw)
        self.assertEqual((d["count"], d["stars"], d["metrics"]["prs"]), (100, 200, 7))
        self.assertEqual(len(d["projects"]), 2)
        self.assertEqual(d["total"], sum(d["series"]))
        self.assertEqual(len(d["series"]), 53)
        self.assertEqual(len(d["towers"]), d["active"])

    def test_incomplete(self):
        with self.assertRaises(ValueError):
            response(False)
        raw = source.local()
        raw["days"]["2026-10-01"] = -10
        with self.assertRaises(ValueError):
            build.render(raw)

    def test_no_activity(self):
        raw = response(activity=False)
        self.assertEqual(source.summarize(raw)["active"], 0)
        self.assertIn("0 TOWERS", build.render(raw)["assets/telemetry/city.svg"])

    def test_rendering(self):
        for raw in [source.local(), response()]:
            files = build.render(raw)
            self.assertEqual(files, build.render(raw))
            for file, text in files.items():
                if file.endswith(".svg"):
                    tree = ElementTree.fromstring(text)
                    self.assertIsNotNone(tree.find("{http://www.w3.org/2000/svg}title"))
                    self.assertNotRegex(
                        text, r"<script|foreignObject|href=|NaN|onload="
                    )
                    self.assertLess(len(text.encode()), 750000)
                    if "animation:" in text:
                        self.assertTrue("prefers-reduced-motion" in text, file)
            for asset in re.findall(r'(?:src|srcset)="([^"]+)"', files["README.md"]):
                self.assertIn(asset, files)

    def test_config(self):
        for url in [
            "javascript:alert(1)",
            "http://user@example.org",
            "https://example.org/)",
        ]:
            with (
                patch.dict(source.CONFIG, portfolio=url),
                self.assertRaises(ValueError),
            ):
                source.portfolio_link()
        with patch.dict(source.CONFIG, portfolio="https://example.org/"):
            self.assertIn(
                "[Launch NEXUS", build.readme(source.summarize(source.local()))
            )

    def test_files(self):
        for f in re.findall(r"\]\(([^)]+)\)", Path("README.md").read_text()):
            if not f.startswith("https://"):
                self.assertTrue(Path(f).exists(), f)
        workflow = Path(".github/workflows/nexus.yml").read_text()
        self.assertNotIn("pull_request_target", workflow)
        self.assertIn("persist-credentials: false", workflow)
        self.assertIn("vars.NEXUS_AUTOCOMMIT == 'true'", workflow)
        self.assertRegex(workflow, "checkout@[0-9a-f]{40}")
