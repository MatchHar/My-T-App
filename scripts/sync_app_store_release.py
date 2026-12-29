#!/usr/bin/env python3
"""Synchronize Apple's public My T version without predicting App Review."""

from __future__ import annotations

import datetime as dt
import json
import re
import urllib.request
from pathlib import Path

APP_ID = "6780299502"
LOOKUP_URL = f"https://itunes.apple.com/lookup?id={APP_ID}&country=ca"
ROOT = Path(__file__).resolve().parents[1]
RECORD = "docs/app-store-release.json"
GUIDE = "docs/FEATURE_AVAILABILITY.md"
READMES = ("README.md", "README.zh-Hans.md", "README.zh-Hant.md")
PUBLIC_FILES = (RECORD, *READMES, GUIDE)
STABLE_KEYS = ("app_id", "track_name", "version", "released_at", "track_view_url", "source")


def version_parts(value: object) -> tuple[int, ...]:
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]+(?:\.[0-9]+){0,2}", value):
        raise ValueError("Apple lookup returned an invalid version")
    parts = tuple(int(part) for part in value.split("."))
    return parts + (0,) * (3 - len(parts))


def release_record(payload: dict, current: dict | None = None) -> dict | None:
    """Reject wrong-app/empty/downgrade data; unchanged listings create no commit."""
    results = payload.get("results", [])
    if payload.get("resultCount") != 1 or len(results) != 1:
        raise ValueError("Apple lookup did not return exactly one My T record")
    app = results[0]
    if str(app.get("trackId")) != APP_ID:
        raise ValueError("Apple lookup returned an unexpected app")
    version = app.get("version")
    candidate_parts = version_parts(version)
    if current and candidate_parts < version_parts(current.get("version")):
        raise ValueError("Apple lookup would move the public version backwards")
    released_at = app.get("currentVersionReleaseDate")
    if not isinstance(released_at, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z", released_at):
        raise ValueError("Missing or invalid public release date")
    released = dt.datetime.strptime(released_at, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
    if released > dt.datetime.now(dt.timezone.utc):
        raise ValueError("Future release date")
    record = {
        "app_id": APP_ID,
        "track_name": "My T Data",
        "version": version,
        "released_at": released_at,
        "track_view_url": f"https://apps.apple.com/app/id{APP_ID}",
        "source": LOOKUP_URL,
        "checked_at": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace(
            "+00:00", "Z"
        ),
    }
    if current and all(current.get(key) == record.get(key) for key in STABLE_KEYS):
        return None
    return record


def marked_line(text: str, label: str, line: str) -> str:
    marker = f"<!-- public-release:{label} -->"
    lines = text.splitlines(keepends=True)
    indexes = [i for i, value in enumerate(lines) if value.rstrip() == marker]
    offset = 1 if label == "current" else 3  # Skip the table header and separator.
    if len(indexes) != 1 or indexes[0] + offset >= len(lines):
        raise ValueError(f"Missing or duplicate release marker {label}")
    i = indexes[0] + offset
    if not lines[i].startswith("**My T " if label == "current" else "| **"):
        raise ValueError(f"Unexpected release line for {label}")
    lines[i] = line + "\n"
    return "".join(lines)


def render(root: Path, record: dict) -> dict[str, str]:
    version = record["version"]
    released = record["released_at"]
    link = "https://apps.apple.com/ca/app/my-t-data/id6780299502"
    result = {RECORD: json.dumps(record, indent=2, ensure_ascii=False) + "\n"}
    for name in READMES:
        day = dt.date.fromisoformat(released[:10])
        if name == "README.md":
            date = f"{day:%B} {day.day}, {day.year} (UTC)"
        else:
            date = f"{day.year} 年 {day.month} 月 {day.day} 日（UTC）"
        line = f"**My T {version}** · [App Store]({link}) · {date}"
        result[name] = marked_line((root / name).read_text(encoding="utf-8"), "current", line)
    guide = (root / GUIDE).read_text(encoding="utf-8")
    for lang, title, source in [
        ("en", "Public App Store", "Apple release time"),
        ("zh-Hans", "App Store 公开版", "Apple 发布时间"),
        ("zh-Hant", "App Store 公開版", "Apple 發布時間"),
    ]:
        row = f"| **{title}** | **{version}** | [{source}]({LOOKUP_URL}) `{released}` · [App Store]({link}) |"
        guide = marked_line(guide, lang, row)
    result[GUIDE] = guide
    return result


def synchronize(root: Path, payload: dict) -> bool:
    for name in PUBLIC_FILES:
        path = root / name
        if not path.is_file() or path.resolve() != root.resolve() / name:
            raise ValueError(f"Expected regular public file {name}")
    current = json.loads((root / RECORD).read_text(encoding="utf-8"))
    record = release_record(payload, current) or current
    # Render everything before changing any file. Keep checked_at stable on retries.
    output = render(root, record)
    changed = False
    for name, content in output.items():
        path = root / name
        if path.read_text(encoding="utf-8") != content:
            path.write_text(content, encoding="utf-8")
            changed = True
    return changed


def main() -> None:
    request = urllib.request.Request(
        LOOKUP_URL,
        headers={"Accept": "application/json", "User-Agent": "My-T-Docs-Version-Sync/1"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if not synchronize(ROOT, payload):
        print("Apple public version and documentation are current.")


if __name__ == "__main__":
    main()
