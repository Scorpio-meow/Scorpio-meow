import json
import os
import re
import sys
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

from profile_art import skyline
from profile_art.city import THEMES

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
ASSETS = ROOT / "assets"
TAIPEI = timezone(timedelta(hours=8))
VERSIONS = 6
QUERY = """
query ($owner: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $owner) {
    contributionsCollection(from: $from, to: $to) {
      contributionCalendar { weeks { contributionDays { date contributionCount } } }
    }
    repositories(first: 100, privacy: PUBLIC, ownerAffiliations: OWNER, orderBy: {field: PUSHED_AT, direction: DESC}) {
      nodes {
        name url isFork primaryLanguage { name }
        refs(refPrefix: "refs/tags/", first: 1, orderBy: {field: TAG_COMMIT_DATE, direction: DESC}) {
          nodes { name target { ... on Commit { committedDate } ... on Tag { target { ... on Commit { committedDate } } } } }
        }
      }
    }
  }
}
"""


def require(name):
    value = os.environ.get(name)
    if not value:
        sys.exit(f"missing environment variable: {name}")
    return value


def fetch(endpoint, owner, token, first, last):
    variables = {"owner": owner, "from": f"{first}T00:00:00Z", "to": f"{last}T23:59:59Z"}
    body = json.dumps({"query": QUERY, "variables": variables}).encode()
    request = Request(endpoint, body, {"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
    with urlopen(request, timeout=30) as response:
        answer = json.load(response)
    if answer.get("errors") or not answer["data"]["user"]:
        sys.exit(f"GitHub API error: {answer.get('errors')}")
    return answer["data"]["user"]


def daily_counts(user):
    weeks = user["contributionsCollection"]["contributionCalendar"]["weeks"]
    return {date.fromisoformat(day["date"]): day["contributionCount"] for week in weeks for day in week["contributionDays"]}


def skyline_block(months):
    total = sum(month.total for month in months)
    detail = "、".join(f"{month.month} 月 {month.total}" for month in months)
    return f"""<p align="center"><picture>
  <source media="(min-width: 900px) and (prefers-color-scheme: dark)" srcset="assets/skyline-night.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/skyline-night-narrow.svg">
  <source media="(max-width: 899px)" srcset="assets/skyline-dawn-narrow.svg">
  <img src="assets/skyline-dawn.svg" alt="近 {len(months)} 個月 {total:,} 次貢獻：{detail}" width="100%">
</picture></p>"""


def language(repo):
    return repo["primaryLanguage"]["name"] if repo["primaryLanguage"] else None


def latest_versions(repositories):
    found = []
    for repo in repositories:
        for tag in repo["refs"]["nodes"]:
            committed = (tag["target"].get("target") or tag["target"]).get("committedDate")
            if committed:
                found.append((datetime.fromisoformat(committed).astimezone(TAIPEI), tag["name"], repo))
    return sorted(found, key=lambda item: item[0], reverse=True)[:VERSIONS]


def unbroken(day):
    return str(day).replace("-", "-&NoBreak;")


def versions_block(repositories):
    own = [repo for repo in repositories if not repo["isFork"]]
    languages = Counter(filter(None, map(language, own)))
    ranking = "、".join(f"{name} {count} 個" for name, count in languages.most_common())
    unmarked = len(own) - languages.total()
    remainder = f"，另外 {unmarked} 個 GitHub 沒有標示語言" if unmarked else ""
    rows = "\n".join(
        f"| [{repo['name']}]({repo['url']}) | [{tag}]({repo['url']}/releases/tag/{quote(tag)}) | {unbroken(when.date())} |"
        for when, tag, repo in latest_versions(own)
    )
    return f"| 專案 | 最新版本 | 日期 |\n| --- | --- | --- |\n{rows}\n\n公開儲存庫 {len(own)} 個（不含 fork）。依主要語言分：{ranking}{remainder}。"


def replace_block(text, marker, content):
    pattern = re.compile(rf"(<!--{marker}:START-->\n).*?(<!--{marker}:END-->)", re.DOTALL)
    if not pattern.search(text):
        sys.exit(f"marker not found: {marker}")
    return pattern.sub(lambda match: f"{match[1]}{content}\n{match[2]}", text)


def main():
    endpoint, owner, token = map(require, ("GITHUB_GRAPHQL_URL", "OWNER", "GITHUB_TOKEN"))
    today = datetime.now(TAIPEI).date()
    first = skyline.recent_months({}, today, skyline.WIDE.months)[0].days[0][0]
    user = fetch(endpoint, owner, token, first, today)
    counts = daily_counts(user)
    text = README.read_text(encoding="utf-8")
    text = replace_block(text, "SKYLINE", skyline_block(skyline.recent_months(counts, today, skyline.WIDE.months)))
    text = replace_block(text, "VERSIONS", versions_block(user["repositories"]["nodes"]))
    for palette in THEMES:
        for suffix, layout in (("", skyline.WIDE), ("-narrow", skyline.NARROW)):
            drawing = skyline.draw(palette, layout, counts, today)
            ASSETS.joinpath(f"skyline-{palette.name}{suffix}.svg").write_text(drawing, encoding="utf-8", newline="\n")
    README.write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
