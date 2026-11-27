"""Draw data/contributions.json as contrib-heatmap.svg.

53 weeks x 7 days of rounded cells, revealed diagonally on load, plus a
Less->More legend and a stats footer. Width is pinned to the README column.

    python scripts/render_heatmap_svg.py [data/contributions.json] [contrib-heatmap.svg]
"""

from __future__ import annotations

import datetime as dt
import json
import sys

SRC = sys.argv[1] if len(sys.argv) > 1 else "data/contributions.json"
DST = sys.argv[2] if len(sys.argv) > 2 else "contrib-heatmap.svg"

WIDTH = 860
PAD_L = 34
PAD_R = 20
TOP = 48
GAP = 3
BG = "#0d1117"
BORDER = "#21262d"
INK = "#d4af37"
MUTED = "#8b949e"
TEXT = "#c9d1d9"
PALETTE = ["#1b1b1f", "#4a3a12", "#7a5f1c", "#a8801f", "#d4af37", "#f2d675"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def main() -> None:
    with open(SRC, encoding="utf-8") as fh:
        data = json.load(fh)

    days = data["days"]
    start = dt.date.fromisoformat(days[0]["date"])
    weeks = (dt.date.fromisoformat(days[-1]["date"]) - start).days // 7 + 1
    cell = (WIDTH - PAD_L - PAD_R - (weeks - 1) * GAP) / weeks
    grid_w = weeks * cell + (weeks - 1) * GAP
    grid_h = 7 * cell + 6 * GAP
    height = int(TOP + grid_h + 62)

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
        f'viewBox="0 0 {WIDTH} {height}" role="img" '
        f'aria-label="Contribution calendar for the last year">',
        "<style>",
        '  text{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace}',
        "  .c{opacity:0;transform:scale(.25);transform-box:fill-box;transform-origin:center;"
        "animation:pop .34s cubic-bezier(.2,.8,.2,1) forwards}",
        "  @keyframes pop{to{opacity:1;transform:scale(1)}}",
        "  .fade{opacity:0;animation:fade .5s ease-out forwards}",
        "  @keyframes fade{to{opacity:1}}",
        "</style>",
        f'<rect width="{WIDTH}" height="{height}" rx="12" fill="{BG}" stroke="{BORDER}"/>',
        f'<text class="fade" x="{PAD_L}" y="26" font-size="13" fill="{INK}" '
        f'style="animation-delay:.15s">sarath@github ~ $ gh contributions --last-year</text>',
        f'<text class="fade" x="{WIDTH - PAD_R}" y="26" font-size="11" fill="{MUTED}" '
        f'text-anchor="end" style="animation-delay:.25s">{esc(data["start"])} → {esc(data["end"])}</text>',
    ]

    # Weekday labels on the usual three rows.
    for slot, label in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        y = TOP + slot * (cell + GAP) + cell * 0.8
        out.append(
            f'<text x="{PAD_L - 8}" y="{y:.1f}" font-size="9" fill="{MUTED}" '
            f'text-anchor="end">{label}</text>'
        )

    # Month labels: first occurrence of each month, skipping cramped neighbours.
    seen, last_x = set(), -99.0
    for d in days:
        date = dt.date.fromisoformat(d["date"])
        if date.month in seen or date.day > 7:
            continue
        seen.add(date.month)
        week = (date - start).days // 7
        x = PAD_L + week * (cell + GAP)
        if x - last_x < 34:
            continue
        last_x = x
        out.append(
            f'<text x="{x:.1f}" y="{TOP - 8}" font-size="9" fill="{MUTED}">'
            f'{MONTHS[date.month - 1]}</text>'
        )

    for d in days:
        date = dt.date.fromisoformat(d["date"])
        week = (date - start).days // 7
        row = (date.weekday() + 1) % 7  # Sunday = 0
        x = PAD_L + week * (cell + GAP)
        y = TOP + row * (cell + GAP)
        delay = 0.3 + week * 0.012 + row * 0.03
        label = f'{d["count"]} contribution{"" if d["count"] == 1 else "s"} on {date.strftime("%b %-d, %Y")}'
        out.append(
            f'<rect class="c" x="{x:.1f}" y="{y:.1f}" width="{cell:.1f}" height="{cell:.1f}" '
            f'rx="{max(2.0, cell * 0.22):.1f}" fill="{PALETTE[min(d["level"], 5)]}" '
            f'style="animation-delay:{delay:.2f}s"><title>{esc(label)}</title></rect>'
        )

    # Footer: stats on the left, legend on the right.
    fy = TOP + grid_h + 26
    stats = (
        f'{data["total"]:,} contributions in the last year  ·  '
        f'{data["active_days"]} active days  ·  '
        f'best day {data["best_day"]["count"]} on {data["best_day"]["date"]}  ·  '
        f'longest streak {data["longest_streak"]}d'
    )
    out.append(
        f'<text class="fade" x="{PAD_L}" y="{fy}" font-size="11" fill="{TEXT}" '
        f'style="animation-delay:1.4s">{esc(stats)}</text>'
    )

    lx = WIDTH - PAD_R - 5 * (cell * 0.75 + GAP) - 88
    out.append(
        f'<text class="fade" x="{lx - 6}" y="{fy}" font-size="9" fill="{MUTED}" '
        f'text-anchor="end" style="animation-delay:1.4s">Less</text>'
    )
    for i in range(5):
        out.append(
            f'<rect x="{lx + i * (cell * 0.75 + GAP):.1f}" y="{fy - 9}" '
            f'width="{cell * 0.75:.1f}" height="{cell * 0.75:.1f}" '
            f'rx="2" fill="{PALETTE[i]}"/>'
        )
    out.append(
        f'<text class="fade" x="{lx + 5 * (cell * 0.75 + GAP) + 6:.1f}" y="{fy}" '
        f'font-size="9" fill="{MUTED}" style="animation-delay:1.4s">More</text>'
    )

    out.append("</svg>")

    with open(DST, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print(f"wrote {DST} ({weeks} weeks, {len(days)} days, {WIDTH}x{height})")


if __name__ == "__main__":
    main()
