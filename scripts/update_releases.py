"""Update the AI Release Radar README and archive from GitHub releases.

Reads the projects listed in sources/repos.json, fetches their recent releases
from the GitHub REST API, keeps stable versions, and regenerates:

- the "Latest Releases" section of README.md (between the RELEASES markers)
- data/releases.json (every release ever detected, the source of truth)
- archive/README.md and archive/YYYY-MM.md (monthly history by category)

Standard library only. Set GITHUB_TOKEN to raise the API rate limit
(60 requests/hour without a token, 1,000+ with the GitHub Actions token).
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from http.client import IncompleteRead
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "sources" / "repos.json"
DATA = ROOT / "data" / "releases.json"
README = ROOT / "README.md"
ARCHIVE_DIR = ROOT / "archive"

START_MARKER = "<!-- RELEASES-START -->"
END_MARKER = "<!-- RELEASES-END -->"

CATEGORIES = {
    "Coding Agents": "🤖",
    "AI SDKs": "🧰",
    "Agents & MCP": "🔗",
    "Local & Open Models": "🦙",
}

PER_PAGE = 30  # release bodies are large; 30 is enough to reach a stable version
NEW_DAYS = 7  # releases newer than this get a 🆕 marker in the README

# Fallback for projects that publish pre-releases without GitHub's "pre-release" flag.
PRERELEASE_TAG = re.compile(
    r"(alpha|beta|preview|nightly|canary|bleeding|snapshot|insider"
    r"|rc\d*$|rc\d*[.\-]|[.\-_]dev\d*$)",
    re.IGNORECASE,
)


def fetch_releases(repo: str, token: str | None, latest_only: bool = False) -> list[dict]:
    # latest_only: ask for the release the maintainers marked "Latest", for projects whose
    # recent list is flooded by pre-release builds (e.g. llama.cpp's hourly bXXXX builds).
    if latest_only:
        url = f"https://api.github.com/repos/{repo}/releases/latest"
    else:
        url = f"https://api.github.com/repos/{repo}/releases?per_page={PER_PAGE}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "ai-release-radar",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    last_error: Exception | None = None
    for attempt in range(3):
        try:
            request = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(request, timeout=60) as response:
                data = json.load(response)
                return [data] if latest_only else data
        except urllib.error.HTTPError as error:
            if error.code in (403, 404, 422):  # rate limit, missing repo: retrying won't help
                raise
            last_error = error
        except (urllib.error.URLError, IncompleteRead, TimeoutError) as error:
            last_error = error
        time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"giving up after 3 attempts: {last_error!r}")


def display_version(tag: str) -> str:
    """'rust-v0.172.0' -> 'v0.172.0', 'ai@7.0.1' -> 'v7.0.1', 'b12849' -> 'b12849'."""
    match = re.search(r"\d+\.\d+.*$", tag)
    return f"v{match.group(0)}" if match else tag


def version_key(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in re.findall(r"\d+", version))


def sort_key(release: dict) -> tuple:
    # Same-day releases (e.g. two maintained major lines) are ordered by version number.
    return (release["published_at"][:10], version_key(release["version"]), release["published_at"])


def select_releases(project: dict, raw: list[dict]) -> list[dict]:
    pattern = re.compile(project["tag_pattern"]) if project.get("tag_pattern") else None
    include_pre = project.get("include_prereleases", False)

    selected = []
    for item in raw:
        tag = item.get("tag_name") or ""
        if item.get("draft") or not item.get("published_at"):
            continue
        if pattern and not pattern.search(tag):
            continue
        if not include_pre and (item.get("prerelease") or PRERELEASE_TAG.search(tag)):
            continue
        selected.append(
            {
                "repo": project["repo"],
                "tag": tag,
                "version": display_version(tag),
                "url": item["html_url"],
                "published_at": item["published_at"],
            }
        )
    return selected


def load_json(path: Path, default):
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return default


def write_text(path: Path, content: str) -> bool:
    """Write with LF line endings; return True if the file changed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_text(encoding="utf-8") == content:
        return False
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(content)
    return True


def md_escape(text: str) -> str:
    return text.replace("|", "\\|")


def render_latest(projects: list[dict], releases: list[dict], now: datetime) -> str:
    latest: dict[str, dict] = {}
    for release in releases:
        current = latest.get(release["repo"])
        if current is None or sort_key(release) > sort_key(current):
            latest[release["repo"]] = release

    cutoff = (now - timedelta(days=NEW_DAYS)).strftime("%Y-%m-%d")
    lines = [f"🆕 = released in the last {NEW_DAYS} days.", ""]

    for category, emoji in CATEGORIES.items():
        rows = []
        for project in projects:
            if project["category"] != category or project["repo"] not in latest:
                continue
            release = latest[project["repo"]]
            date = release["published_at"][:10]
            new = " 🆕" if date >= cutoff else ""
            rows.append(
                (
                    sort_key(release),
                    f"| [{md_escape(project['name'])}](https://github.com/{project['repo']}) "
                    f"| [`{md_escape(release['version'])}`]({release['url']}){new} | {date} |",
                )
            )
        if not rows:
            continue
        rows.sort(key=lambda row: row[0], reverse=True)
        lines += [
            f"### {emoji} {category}",
            "",
            "| Project | Version | Released |",
            "| --- | --- | --- |",
            *(row for _, row in rows),
            "",
        ]
    return "\n".join(lines).rstrip() + "\n"


UPDATED_PREFIX = "_Last automatic update:"


def update_readme(body: str, now: datetime) -> bool:
    text = README.read_text(encoding="utf-8")
    start = text.find(START_MARKER)
    end = text.find(END_MARKER)
    if start == -1 or end == -1 or end < start:
        raise SystemExit(f"README.md must contain {START_MARKER} and {END_MARKER}")

    # Keep the previous date when the releases are unchanged, so no empty commit is made.
    current = text[start + len(START_MARKER) : end].strip("\n")
    first_line, _, rest = current.partition("\n")
    if first_line.startswith(UPDATED_PREFIX) and rest.strip("\n") == body.strip("\n"):
        return False

    date = f"{now.day} {now.strftime('%B %Y')}"
    header = f"{UPDATED_PREFIX} {date} · [Browse the full archive →](archive/README.md)_"
    updated = text[: start + len(START_MARKER)] + "\n" + header + "\n\n" + body + text[end:]
    return write_text(README, updated)


def render_archive(projects: list[dict], releases: list[dict]) -> dict[Path, str]:
    names = {project["repo"]: project["name"] for project in projects}
    categories = {project["repo"]: project["category"] for project in projects}

    by_month: dict[str, list[dict]] = defaultdict(list)
    for release in releases:
        by_month[release["published_at"][:7]].append(release)

    files: dict[Path, str] = {}
    index = [
        "# 📚 Release Archive",
        "",
        "Every release detected by [AI Release Radar](../README.md), organized by month.",
        "",
        "| Month | Releases |",
        "| --- | --- |",
    ]
    for month in sorted(by_month, reverse=True):
        month_releases = by_month[month]
        label = datetime.strptime(month, "%Y-%m").strftime("%B %Y")
        index.append(f"| [{label}]({month}.md) | {len(month_releases)} |")

        page = [f"# {label}", "", f"[← Back to the archive](README.md)", ""]
        for category, emoji in CATEGORIES.items():
            items = [r for r in month_releases if categories.get(r["repo"]) == category]
            if not items:
                continue
            items.sort(key=sort_key, reverse=True)
            page += [f"## {emoji} {category}", "", "| Date | Project | Version |", "| --- | --- | --- |"]
            for release in items:
                name = md_escape(names.get(release["repo"], release["repo"]))
                page.append(
                    f"| {release['published_at'][:10]} | {name} "
                    f"| [`{md_escape(release['version'])}`]({release['url']}) |"
                )
            page.append("")
        files[ARCHIVE_DIR / f"{month}.md"] = "\n".join(page).rstrip() + "\n"

    files[ARCHIVE_DIR / "README.md"] = "\n".join(index) + "\n"
    return files


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN")
    projects = [p for p in load_json(SOURCES, []) if p.get("enabled", True)]
    unknown = {p["category"] for p in projects} - CATEGORIES.keys()
    if unknown:
        raise SystemExit(f"Unknown categories in {SOURCES.name}: {sorted(unknown)}")

    stored = {(r["repo"], r["tag"]): r for r in load_json(DATA, [])}
    failures = []
    added = 0

    for project in projects:
        try:
            raw = fetch_releases(project["repo"], token, project.get("latest_only", False))
        except Exception as error:  # keep going: one broken repo must not block the others
            failures.append(project["repo"])
            print(f"::warning::{project['repo']}: {error}", file=sys.stderr)
            continue
        for release in select_releases(project, raw):
            key = (release["repo"], release["tag"])
            if key not in stored:
                added += 1
            stored[key] = release
        print(f"ok  {project['repo']}")

    # Only show and archive projects that are still listed and enabled.
    tracked = {p["repo"] for p in projects}
    releases = sorted(
        (r for r in stored.values() if r["repo"] in tracked),
        key=lambda r: (r["published_at"], r["repo"], r["tag"]),
        reverse=True,
    )

    changed = write_text(DATA, json.dumps(sorted(stored.values(), key=lambda r: (r["repo"], r["tag"])), indent=2, ensure_ascii=False) + "\n")
    now = datetime.now(timezone.utc)
    changed |= update_readme(render_latest(projects, releases, now), now)
    for path, content in render_archive(projects, releases).items():
        changed |= write_text(path, content)

    print(f"{added} new release(s), {len(failures)} failure(s), files changed: {changed}")
    if failures and len(failures) == len(projects):
        return 1  # everything failed: likely a network or token problem, make the run red
    return 0


if __name__ == "__main__":
    sys.exit(main())
