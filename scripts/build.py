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
    label = "Portfolio" if link.startswith("https:") else "Portfolio source"
    url = "https://github.com/" + d["login"]
    parts = [
        picture("hero/nexus", "Abhishek Yadav · Software developer · @abhskyd"),
        "I build command-line tools, systems software, and web applications. "
        "I'm interested in Rust, responsive terminal interfaces, and developer tooling.",
        f"[Website](https://abhskyd.github.io/) · [Repositories]({url}?tab=repositories) · [{label}]({link})",
    ]
    if d["projects"]:
        parts.append("## Technologies")
        stacks = list(dict.fromkeys(tech for project in d["projects"] for tech in project["stack"]))
        parts.append(" · ".join(stacks))
        parts.append("## Projects")
        projects = []
        for project in d["projects"]:
            line = f"- **[{project['title']}]({project['url']})** — {project['detail']}"
            if project.get("demo"):
                line += f" [Live site]({project['demo']})."
            projects.append(line)
        parts.append("\n".join(projects))

    parts.append("## GitHub activity")
    if live:
        parts += [
            picture("telemetry/dashboard", "GitHub activity and language distribution"),
            d["scope"],
        ]
    else:
        parts.append(
            f"[View contributions and activity on GitHub]({url}#js-contribution-activity)."
        )

    parts += [
        "<details>\n<summary>Activity visualizations</summary>",
        picture("telemetry/city", "Isometric contribution activity"),
        d["scope"],
        "Each tower represents an active day; height shows contributions."
        if live else "Each tower represents a commit from the three featured repository histories.",
        picture("telemetry/activity", "Activity heatmap"),
        "[Data and methodology](DATA.md)",
        "</details>",
    ]
    return "\n\n".join(parts) + "\n"


def table(d):
    lines = [
        "# Activity data",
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
        "assets/branding/mark.svg": svg(100, 100, "Terminal prompt logo", MARK, False),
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
