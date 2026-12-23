# Profile maintenance

The native profile lives in [README.md](README.md). The [Next.js site](portfolio/) builds independently from the same generated data. The square [AY avatar](assets/branding/avatar.png) is ready for a manual profile photo change. GitHub account settings are outside the generator.

## Rebuild and verify

Run from the repository root using Python 3.12 or later. The generator uses only the standard library.

```sh
python3 scripts/build.py
python3 scripts/build.py --check
python3 -m unittest discover -s tests
```

Edit the project selection and optional HTTPS deployment URL in [config/profile.json](config/profile.json). Edit the README structure in [scripts/build.py](scripts/build.py). The generated README is replaced on refresh. Project descriptions are curated from documentation and manifests, so new repositories enter the aggregate automatically and require editorial selection to become cards.

The monogram, profile banner and legacy visualization artwork live in [visual.py](scripts/visual.py). The city, dashboard, project art and heatmap live in [panels.py](scripts/panels.py). All images have a static first frame. Internal CSS adds motion only where the renderer supports it and the device permits it. The terminal is a simulation. The snake traces a fixed path through the chart. Only the site accepts input. To rasterize a changed avatar, run `rsvg-convert assets/branding/avatar.svg -o assets/branding/avatar.png`.

## Data provenance

[DATA.md](DATA.md) contains the numeric data behind the charts. The initial version uses [a local Git snapshot](config/git.json) of three main branches. It covers Oct 1–2, 2026 in IST. No live star or PR totals are implied. Finder's manifest and source confirm the Rust TUI, the existing portfolio documents the Next.js shell, and the tap formula describes the two installation paths. The existing portfolio's sample project entries were excluded.

| Measurement | Local snapshot | GitHub refresh |
| --- | --- | --- |
| Activity | Author name Abhishek Yadav on three origin/main histories | GitHub contribution calendar for 365 completed UTC dates through yesterday |
| Trend | 48 hourly buckets in IST | Seven-day buckets from the start, with a final partial bucket |
| Towers | One per commit, height by additions plus deletions, including lockfiles | One per active date, height by daily calendar count |
| Language mix | Git blob sizes for .rs, .py, .sh, .js, .mjs, .css and .rb | Count of owned public repositories by primary language, including forks and unclassified repositories |
| Stars and forks | Omitted | Sum of stargazers and count of repositories marked as forks in the owner inventory |
| PRs | Omitted | Public GitHub issue search for PRs authored in the same date range, all states |
| Commit, issue and review contributions | Git commits only | Separate GraphQL contribution counters, which may differ from raw event totals |

The calendar follows GitHub visibility rules and can include anonymized counts. It is labeled separately from public-only repository and search statistics. Height uses log(1 + count) to preserve small values. Window patterns and illuminated antennas are decorative. Language distribution describes projects, never proficiency.

To reproduce the original snapshot, pass three clone directories to `python3 scripts/snapshot.py` in the order finder, abhskyd.github.io, homebrew-tap. Use the revisions recorded in the JSON as origin/main. The export contains abbreviated commit IDs, times, line counts and file-size aggregates. Review this file before publishing.

## Public refresh

```sh
GH_TOKEN="$(gh auth token)" python3 scripts/build.py --refresh
python3 scripts/build.py --check
```

Use a public-only token or the workflow token. Do not use a token that can see private contributions. [source.py](scripts/source.py) requests one GraphQL calendar, paginated REST public repositories (100 per page), and one public PR search. Transient requests retry twice. Near-exhausted budgets and incomplete calendars fail before writing files. The filtered cache at `config/public.json` is reused for offline builds. No raw responses, tokens or emails are stored. A successful refresh replaces the local view. Update the portfolio build after a data refresh.

The [scheduled workflow](.github/workflows/nexus.yml) runs on the default branch of abhskyd/abhskyd at 03:27 UTC or on manual dispatch. It pins checkout by commit, disables persisted credentials and grants only repository contents write permission for the generation job. The commit step is disabled until the repository variable `NEXUS_AUTOCOMMIT` equals `true`. It stages generated paths, skips identical output and never force-pushes. A new day changes the rolling date window. Branch protection may block direct automation.

## Release checks

Verify the public inventory and links, open the GitHub-rendered README on both themes and run the browser checks in the portfolio directory. Use the deployed site's actual URL in the profile configuration. Until then the README links to the source directory. No deployment or GitHub account change is part of a local build.
