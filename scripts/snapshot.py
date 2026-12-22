"""Rebuild the small, auditable Git snapshot from three explicit clones."""

import json
from pathlib import Path
import subprocess
import sys

EXT = {
    ".js": "JavaScript",
    ".mjs": "JavaScript",
    ".rs": "Rust",
    ".py": "Python",
    ".css": "CSS",
    ".sh": "Shell",
    ".rb": "Ruby",
}
CONFIG = json.loads(Path("config/profile.json").read_text())


def collect(folder, name):
    def git(*args):
        return subprocess.check_output(["git", "-C", folder, *args], text=True).strip()

    ref = "origin/main"
    assert (
        git("remote", "get-url", "origin")
        .removesuffix(".git")
        .endswith(f"abhskyd/{name}")
    )
    commits = []
    for line in git("log", ref, "--format=%h %aI %an").splitlines():
        sha, stamp, author = line.split(" ", 2)
        if author != CONFIG["name"]:
            continue
        changes = git("diff-tree", "--root", "--no-commit-id", "-r", "--numstat", sha)
        lines = sum(
            int(n)
            for row in changes.splitlines()
            for n in row.split()[:2]
            if n.isdigit()
        )
        commits.append(dict(id=sha, date=stamp[:10], time=stamp[11:16], lines=lines))
    languages = {}
    for row in git("ls-tree", "-rl", ref).splitlines():
        info, path = row.split("\t")
        lang = EXT.get(Path(path).suffix)
        if lang:
            languages[lang] = languages.get(lang, 0) + int(info.split()[-1])
    return dict(
        name=name,
        ref=git("rev-parse", "--short", ref),
        commits=commits,
        languages=languages,
        primary=max(languages, key=languages.get),
    )


if __name__ == "__main__":
    repos = [
        collect(folder, name)
        for folder, name in zip(sys.argv[1:], CONFIG["projects"], strict=True)
    ]
    Path("config/git.json").write_text(json.dumps(repos, indent=2) + "\n")
