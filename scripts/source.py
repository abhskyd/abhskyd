"""Public aggregates only. Never persist raw API responses or access tokens."""

from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlparse
import json
import os
import time

CONFIG = json.loads(Path("config/profile.json").read_text())
LOGIN = CONFIG["login"]
QUERY = """
query Nexus($login:String!, $from:DateTime!, $to:DateTime!) {
  user(login:$login) {
    login
    contributionsCollection(from:$from,to:$to) {
      totalCommitContributions totalIssueContributions
      totalPullRequestContributions totalPullRequestReviewContributions
      totalRepositoryContributions restrictedContributionsCount
      contributionCalendar { totalContributions weeks {
        contributionDays { date contributionCount }
      } }
    }
  }
}
"""


def request(endpoint, body=None):
    token = os.environ.get("GH_TOKEN")
    if not token:
        raise ValueError("Set GH_TOKEN to refresh GitHub data")
    headers = {
        "User-Agent": "nexus-profile",
        "Authorization": "Bearer " + token,
        "Accept": "application/vnd.github+json",
        "Content-Type": "application/json",
    }
    req = Request(
        "https://api.github.com/" + endpoint,
        json.dumps(body).encode() if body else None,
        headers,
    )
    for attempt in range(3):
        try:
            with urlopen(req, timeout=30) as response:
                if int(response.headers.get("X-RateLimit-Remaining", 100)) < 5:
                    raise RuntimeError("GitHub API budget nearly exhausted")
                data = json.load(response)
                if isinstance(data, dict) and data.get("errors"):
                    raise ValueError("Incomplete GraphQL response")
                return data
        except URLError as err:
            if attempt == 2 or (isinstance(err, HTTPError) and err.code < 500):
                raise
            time.sleep(2**attempt)


def fetch(end=None, api=request):
    end = end or datetime.now(timezone.utc).date() - timedelta(days=1)
    start = end - timedelta(days=364)
    args = {"login": LOGIN, "from": f"{start}T00:00:00Z", "to": f"{end}T23:59:59Z"}
    user = api("graphql", dict(query=QUERY, variables=args))["data"]["user"]
    if user["login"] != LOGIN:
        raise ValueError("Unexpected GitHub login")
    c = user["contributionsCollection"]
    calendar = c["contributionCalendar"]
    days = {
        d["date"]: d["contributionCount"]
        for w in calendar["weeks"]
        for d in w["contributionDays"]
    }
    expected = [str(start + timedelta(days=i)) for i in range(365)]
    if sorted(days) != expected or sum(days.values()) != calendar["totalContributions"]:
        raise ValueError("Incomplete GitHub calendar")
    repos = []
    for page in range(1, 21):
        batch = api(f"users/{LOGIN}/repos?type=owner&per_page=100&page={page}")
        for r in batch:
            if r["private"] or r["owner"]["login"] != LOGIN:
                continue
            repos.append(
                dict(
                    name=r["name"],
                    primary=r["language"] or "Other",
                    stars=r["stargazers_count"],
                    fork=r["fork"],
                    archived=r["archived"],
                    pushed=(r["pushed_at"] or r["created_at"])[:10],
                )
            )
        if len(batch) < 100:
            break
    else:
        raise ValueError("Repository pagination exceeded")
    if not repos or len(set(r["name"] for r in repos)) != len(repos):
        raise ValueError("Missing or duplicated repositories")
    search = urlencode(
        {"q": f"author:{LOGIN} type:pr is:public created:{start}..{end}", "per_page": 1}
    )
    prs = api("search/issues?" + search)
    if prs["incomplete_results"]:
        raise ValueError("Incomplete PR search")
    metrics = dict(
        commits=c["totalCommitContributions"],
        issues=c["totalIssueContributions"],
        reviews=c["totalPullRequestReviewContributions"],
        prs=prs["total_count"],
        restricted=c["restrictedContributionsCount"],
    )
    return dict(
        mode="github",
        repos=sorted(repos, key=lambda r: r["name"]),
        days=days,
        metrics=metrics,
    )


def local():
    repos = json.loads(Path("config/git.json").read_text())
    days = Counter()
    for repo in repos:
        for c in repo["commits"]:
            days[c["date"]] += 1
    return dict(
        mode="git",
        repos=repos,
        days=dict(sorted(days.items())),
        metrics={"commits": sum(days.values())},
    )


def summarize(raw):
    live = raw["mode"] == "github"
    repos, days, metrics = raw["repos"], raw["days"], raw["metrics"]
    if not days or any(
        type(n) is not int or n < 0
        for n in list(days.values()) + list(metrics.values())
    ):
        raise ValueError("Invalid counters")
    first, last = min(days), max(days)
    projects, towers, languages = [], [], Counter()
    by_name = {r["name"]: r for r in repos}
    for name, card in CONFIG["projects"].items():
        if name not in by_name:
            continue
        r = by_name[name]
        if live:
            stat = f"{r['stars']} stars"
            status = "Archived" if r["archived"] else "Pushed " + r["pushed"]
        else:
            stat = f"{len(r['commits'])} commits"
            status = "main @ " + r["ref"]
        projects.append(
            dict(
                **card,
                name=name,
                stat=stat,
                status=status,
                url=f"https://github.com/{LOGIN}/{name}",
            )
        )
    if live:
        languages.update(r["primary"] for r in repos)
        for day, n in sorted(days.items()):
            if n:
                towers.append(dict(label=day, value=n))
        series = [
            sum(list(v)) for v in chunks(list(dict(sorted(days.items())).values()), 7)
        ]
        scope = f"GitHub calendar · {first} to {last}"
        unit = "Contributions"
    else:
        hours = Counter()
        for r in repos:
            languages.update(r["languages"])
            for c in r["commits"]:
                towers.append(dict(label=f"{r['name']} / {c['id']}", value=c["lines"]))
                hours[
                    int(c["time"][:2])
                    + (date.fromisoformat(c["date"]) - date.fromisoformat(first)).days
                    * 24
                ] += 1
        series = [hours[i] for i in range(len(days) * 24)]
        scope = f"Git snapshot · {first} to {last} · IST"
        unit = "Commits"
    top = languages.most_common(6)
    if len(languages) > 6:
        top = top[:5] + [("Remaining", sum(v for _, v in languages.most_common()[5:]))]
    return dict(
        login=LOGIN,
        live=live,
        scope=scope,
        unit=unit,
        total=sum(days.values()),
        days=dict(sorted(days.items())),
        active=sum(n > 0 for n in days.values()),
        series=series,
        metrics=metrics,
        projects=projects,
        count=len(repos),
        forks=sum(bool(r.get("fork")) for r in repos),
        stars=sum(r.get("stars", 0) for r in repos) if live else None,
        languages=[dict(name=k, value=v) for k, v in top],
        towers=towers,
    )


def chunks(seq, size):
    for start in range(0, len(seq), size):
        yield seq[start : start + size]


def portfolio_link():
    url = CONFIG.get("portfolio")
    if not url:
        return "portfolio/"
    parsed = urlparse(url)
    if (
        parsed.scheme != "https"
        or not parsed.hostname
        or parsed.username
        or any(c in url for c in "()<> \n")
    ):
        raise ValueError("Expected a deployed HTTPS portfolio URL")
    return url
