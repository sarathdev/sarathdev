"""Render info-card.svg — a neofetch-style panel, line by line.

Keep the story here and not the numbers: the contribution graph already covers
GitHub stats, so this card is role, stack and what you have shipped.

    python scripts/make_info_card.py [info-card.svg]
"""

from __future__ import annotations

import sys

DST = sys.argv[1] if len(sys.argv) > 1 else "info-card.svg"

WIDTH, HEIGHT = 490, 440
BG, BORDER = "#0d1117", "#21262d"
INK, TEXT, MUTED = "#d4af37", "#c9d1d9", "#8b949e"
FS = 12
KEY_X, VAL_X = 22, 108
LINE_H, EXTRA_H = 34, 20

ROWS = [
    ("Now", ["iOS Developer · Swift & SwiftUI"]),
    ("Exp", ["7+ years building iOS apps"]),
    ("Stack", ["Swift · SwiftUI · UIKit · Obj-C", "Combine · Core Data · Xcode"]),
    ("Also", ["C# · .NET · TypeScript"]),
    ("Builds", ["DeepSeekSDK · AIRouterSDK", "Covid-19 Update · Circle-Di-Graph"]),
    ("Open", ["49 public repos · since 2015"]),
    ("Links", ["iosappdreams.blogspot.in", "linkedin.com/in/sarath-sasi-ios"]),
]
MARK = "▌"


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def main() -> None:
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" '
        f'aria-label="Info card: Sarath Sasi, iOS developer">',
        "<style>",
        '  text{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace;'
        f"font-size:{FS}px}}",
        "  .line{opacity:0;transform:translateX(-6px);"
        "animation:slide .32s ease-out forwards}",
        "  @keyframes slide{to{opacity:1;transform:translateX(0)}}",
        "  .bar{animation:grow .6s ease-out .1s backwards}",
        "  @keyframes grow{from{opacity:0}}",
        "</style>",
        f'<rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="12" '
        f'fill="{BG}" stroke="{BORDER}"/>',
        f'<circle cx="22" cy="20" r="4" fill="#ff5f56"/>',
        f'<circle cx="37" cy="20" r="4" fill="#ffbd2e"/>',
        f'<circle cx="52" cy="20" r="4" fill="#27c93f"/>',
        f'<text class="line" x="{KEY_X}" y="24" fill="{MUTED}" style="animation-delay:.05s">'
        f"neofetch · sarath@github</text>",
        f'<line x1="{KEY_X}" y1="38" x2="{WIDTH - KEY_X}" y2="38" stroke="{BORDER}"/>',
        f'<text class="line" x="{KEY_X}" y="72" fill="{INK}" font-size="17" font-weight="600" '
        f'style="animation-delay:.15s">Sarath Sasi</text>',
        f'<text class="line" x="{KEY_X}" y="94" fill="{TEXT}">iOS Developer · Swift, UIKit, SwiftUI</text>',
    ]

    y = 134
    delay = 0.35
    for key, values in ROWS:
        out.append(
            f'<text class="line" x="{KEY_X}" y="{y}" fill="{INK}" font-weight="600" '
            f'style="animation-delay:{delay:.2f}s">{esc(key)}</text>'
        )
        for i, value in enumerate(values):
            out.append(
                f'<text class="line" x="{VAL_X}" y="{y + i * (FS + 6)}" fill="{TEXT}" '
                f'style="animation-delay:{delay + i * 0.06:.2f}s">{esc(value)}</text>'
            )
        y += LINE_H + (len(values) - 1) * EXTRA_H
        delay += 0.16

    out.append(
        f'<text class="line" x="{KEY_X}" y="{HEIGHT - 20}" fill="{MUTED}" '
        f'style="animation-delay:{delay + 0.1:.2f}s">{esc(MARK)} open to iOS &amp; AI work</text>'
    )
    out.append("</svg>")

    with open(DST, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print(f"wrote {DST} ({WIDTH}x{HEIGHT}, {len(ROWS)} rows)")


if __name__ == "__main__":
    main()
