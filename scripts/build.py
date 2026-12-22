"""Generate the complete native experience and the portfolio's static inputs."""

import argparse
import json
from pathlib import Path
from xml.etree import ElementTree
import panels
import source
from visual import MARK, STYLE, signature, avatar, core, group, hero, svg

CACHE = Path("config/public.json")


def picture(asset, alt):
    image = f'<img width="100%" src="assets/{asset}.svg" alt="{alt}">'
    if asset in {"telemetry/terminal", "telemetry/matrix", "telemetry/dashboard"}:
        return f'<picture>\n  <source media="(max-width: 650px)" srcset="assets/{asset}-compact.svg">\n  {image}\n</picture>'
    return image


def readme(d):
    live = d["live"]
    link = source.portfolio_link()
    label = (
        "Launch NEXUS ↗"
        if link.startswith("https:")
        else "Interactive NEXUS · source & local preview"
    )
    url = "https://github.com/" + d["login"]
    parts = [
        picture(
            "hero/nexus",
            "Abhishek Yadav · @abhskyd · Software developer · NEXUS Singularity 1.0",
        ),
        f"**[{label}]({link})** &nbsp; / &nbsp; [Repositories]({url}?tab=repositories) &nbsp; / &nbsp; [Data notes](ENGINE.md)",
        "I build tools for people who like to keep their hands on the keyboard. That includes a file manager you can drive with Vim motions and a website you can explore from a shell.",
        picture(
            "telemetry/terminal",
            "Identity core · Abhishek Yadav · terminal interfaces and developer tools",
        ),
    ]
    if d["projects"]:
        parts += [
            picture(
                "telemetry/matrix",
                "Technology matrix · stacks are listed with each project below.",
            ),
            "## 03　Project universe",
        ]
    for p in d["projects"]:
        parts += [
            '<a href="'
            + p["url"]
            + '">'
            + picture(
                "projects/" + p["art"],
                p["title"]
                + " · "
                + p["architecture"]
                + " · "
                + p["stat"]
                + " · "
                + p["status"],
            )
            + "</a>",
            f"**[{p['title']} ↗]({p['url']})**　{p['detail']}"
            + (f" [Website ↗]({p['demo']})" if "demo" in p else ""),
            " · ".join(p["stack"]),
        ]
    parts += [
        picture(
            "telemetry/city",
            "Isometric contribution city. Height uses a logarithmic scale.",
        ),
        f"**{d['scope']}**  \n"
        + (
            "Each tower represents an active day. Height tracks contributions."
            if live
            else "Each tower represents one authored commit across the three featured main branches. Height tracks additions plus deletions. This snapshot covers only these local Git histories."
        ),
        picture(
            "telemetry/dashboard",
            "Development telemetry · activity and language distribution",
        ),
        f"**{d['total']} {d['unit'].lower()}** across **{d['active']} active days** · {d['count']} "
        + ("public repositories owned by @abhskyd" if live else "featured repositories")
        + " · [Accessible data table](DATA.md)",
        "## 06　Research & learning",
        "How can a terminal stay responsive while it reads files, searches paths and checks Git status? I’m interested in the boundary between systems programming and interface design, from background work in Rust to keyboard navigation in React.",
        picture(
            "telemetry/activity",
            "Activity pulse · each cell is one "
            + ("day" if live else "hour")
            + " · see the data table for counts.",
        ),
    ]
    if live:
        m = d["metrics"]
        parts += [
            f"Across the calendar window, GitHub reports **{m['commits']} commit contributions**, **{m['issues']} issue contributions** and **{m['reviews']} reviews**. Public search found **{m['prs']} PRs** opened by @abhskyd. The owned public repositories include **{d['forks']} forks** and have **{d['stars']} stars** in total."
        ]
        if m["restricted"]:
            parts += [
                "Calendar totals can include anonymized activity. See the data notes for scope."
            ]
    else:
        parts += [
            "The two rows follow October 1 and 2, 2026, from midnight to midnight in India. [Browse public pull requests ↗](https://github.com/pulls?q=is%3Apr+author%3Aabhskyd+is%3Apublic)"
        ]
    parts += [
        "## 08　Contact",
        f"[GitHub · @abhskyd]({url})　/　[Project issues]({url}/finder/issues)　/　[How NEXUS works](ENGINE.md)",
    ]
    parts += [
        '<picture>\n  <source media="(prefers-color-scheme: light)" srcset="assets/branding/light.svg">\n  <img width="100%" src="assets/branding/dark.svg" alt="Abhishek // NEXUS · Singularity 1.0">\n</picture>'
    ]
    return "\n\n".join(parts) + "\n"


def table(d):
    lines = [
        "# NEXUS data",
        d["scope"],
        "## " + d["unit"],
        "| Date | Count |",
        "| --- | ---: |",
    ]
    lines.extend(f"| {day} | {n} |" for day, n in d["days"].items())
    lines += [
        "",
        "## Language distribution",
        "",
        "| Language | "
        + ("Primary repositories" if d["live"] else "Source bytes")
        + " |",
        "| --- | ---: |",
    ]
    lines.extend(f"| {item['name']} | {item['value']} |" for item in d["languages"])
    if not d["live"]:
        lines += ["", "## Towers", "", "| Commit | Changed lines |", "| --- | ---: |"]
        lines.extend(f"| {item['label']} | {item['value']} |" for item in d["towers"])
        lines += [
            "",
            "## Hourly counts in IST",
            "",
            "| Date | Counts from 00 through 23 |",
            "| --- | --- |",
        ]
        for day, counts in zip(d["days"], source.chunks(d["series"], 24)):
            lines.append(f"| {day} | {', '.join(map(str, counts))} |")
    return "\n".join(lines) + "\n"


def render(raw):
    d = source.summarize(raw)
    outputs = {
        "README.md": readme(d),
        "DATA.md": table(d),
        "assets/hero/nexus.svg": hero(),
        "assets/branding/avatar.svg": avatar(),
        "assets/branding/mark.svg": svg(100, 100, "AY", MARK, False),
        "portfolio/public/horizon.svg": svg(
            800, 800, "Event horizon", group(400, 400, core()), False
        ),
        "portfolio/app/icon.svg": avatar(),
        "portfolio/app/data.json": json.dumps(d, indent=2, ensure_ascii=False) + "\n",
    }
    for name, fn in [
        ("terminal", panels.compact_terminal),
        ("matrix", panels.compact_matrix),
        ("dashboard", panels.compact_dashboard),
    ]:
        outputs[f"assets/telemetry/{name}-compact.svg"] = fn(d)
    for mode in ["light", "dark"]:
        outputs[f"assets/branding/{mode}.svg"] = signature(mode == "light")
    outputs["portfolio/public/still.svg"] = outputs[
        "portfolio/public/horizon.svg"
    ].replace(STYLE, "")
    outputs["portfolio/public/mark.svg"] = outputs["assets/branding/mark.svg"]
    for key, fn in [
        ("terminal", panels.terminal),
        ("matrix", panels.matrix),
        ("city", panels.city),
        ("dashboard", panels.telemetry),
        ("activity", panels.heatmap),
    ]:
        outputs[f"assets/telemetry/{key}.svg"] = fn(d)
    for i, p in enumerate(d["projects"], 1):
        outputs["assets/projects/" + p["art"] + ".svg"] = panels.project(p, i)
        outputs["portfolio/public/" + p["art"] + ".svg"] = svg(
            400, 300, p["title"], group(200, 150, panels.art(p["art"])), False
        )
    for file, text in outputs.items():
        if file.endswith(".svg"):
            ElementTree.fromstring(text)
    return outputs


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--refresh", action="store_true")
    parser.add_argument("--check", action="store_true")
    opts = parser.parse_args()
    raw = (
        source.fetch()
        if opts.refresh
        else json.loads(CACHE.read_text())
        if CACHE.exists()
        else source.local()
    )
    files = render(raw)
    if opts.refresh:
        files[str(CACHE)] = json.dumps(raw, indent=2) + "\n"
    for name, text in files.items():
        file = Path(name)
        if not file.exists() or file.read_text() != text:
            if opts.check:
                raise SystemExit("Stale file " + name)
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(text)
    print(f"{len(files)} outputs verified ({raw['mode']})")
