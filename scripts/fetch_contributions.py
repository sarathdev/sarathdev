"""Scrape the public contribution calendar — no token, no API.

GitHub renders /users/<name>/contributions as server HTML, so a plain GET is
enough. Writes data/contributions.json with per-day levels plus streak stats.

    python scripts/fetch_contributions.py [username] [out.json]
"""

from __future__ import annotations

import datetime as dt
import json
import re
import sys
from collections import Counter

import requests
from bs4 import BeautifulSoup

USER = sys.argv[1] if len(sys.argv) > 1 else "sarathdev"
OUT = sys.argv[2] if len(sys.argv) > 2 else "data/contributions.json"

URL = f"https://github.com/users/{USER}/contributions"
COUNT_RE = re.compile(r"^(\d+)\s+contribution")


def count_from_tooltip(text: str) -> int:
    match = COUNT_RE.match(text.strip())
    return int(match.group(1)) if match else 0


def main() -> None:
    resp = requests.get(URL, headers={"User-Agent": "profile-readme/1.0"}, timeout=30)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    tips = {}
    for tip in soup.find_all("tool-tip"):
        if tip.get("for"):
            tips[tip["for"]] = tip.get_text(" ", strip=True)

    days = []
    for cell in soup.select("td.ContributionCalendar-day"):
        date = cell.get("data-date")
        if not date:
            continue
        days.append(
            {
                "date": date,
                "level": int(cell.get("data-level", 0)),
                "count": count_from_tooltip(tips.get(cell.get("id", ""), "")),
            }
        )

    if not days:
        raise SystemExit("no contribution cells found — GitHub markup may have changed")

    days.sort(key=lambda d: d["date"])
    by_date = {d["date"]: d["count"] for d in days}

    # Streaks over the returned window.
    longest = run = 0
    for d in days:
        run = run + 1 if d["count"] > 0 else 0
        longest = max(longest, run)

    current = 0
    end = dt.date.fromisoformat(days[-1]["date"])
    for i in range(len(days) + 1):
        key = (end - dt.timedelta(days=i)).isoformat()
        if key not in by_date:
            break
        if by_date[key] > 0:
            current += 1
        else:
            break

    best = max(days, key=lambda d: d["count"])
    monthly = Counter()
    for d in days:
        monthly[d["date"][:7]] += d["count"]

    payload = {
        "user": USER,
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "start": days[0]["date"],
        "end": days[-1]["date"],
        "total": sum(d["count"] for d in days),
        "active_days": sum(1 for d in days if d["count"] > 0),
        "current_streak": current,
        "longest_streak": longest,
        "best_day": {"date": best["date"], "count": best["count"]},
        "monthly": dict(sorted(monthly.items())),
        "days": days,
    }

    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2)
        fh.write("\n")

    print(
        f"{USER}: {payload['total']} contributions, "
        f"{payload['active_days']}/{len(days)} active days, "
        f"best {payload['best_day']['count']} on {payload['best_day']['date']} -> {OUT}"
    )


if __name__ == "__main__":
    main()
