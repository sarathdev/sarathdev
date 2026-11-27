"""Turn portrait.png into ascii-portrait.svg — one-colour ASCII that types in.

GitHub strips <script> and most inline CSS from READMEs but happily renders an
SVG placed via <img>, including its CSS keyframes. So the motion lives in here.

    python scripts/ascii_to_svg.py [portrait.png] [ascii-portrait.svg] [--blocks]
"""

from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageFilter

SRC = sys.argv[1] if len(sys.argv) > 1 else "portrait.png"
DST = sys.argv[2] if len(sys.argv) > 2 else "ascii-portrait.svg"
BLOCKS = "--blocks" in sys.argv

COLS = 88
# Photos read best on a glyph ramp; a flat logo mark reads best on blocks.
RAMP = " \u2591\u2592\u2593\u2588" if BLOCKS else " .:-=+*#%@"
INK = "#d4af37"      # matches the mark in the avatar
BG = "#0d1117"

WIDTH = 370
CELL_H = 8.2
CHAR_ASPECT = 0.6     # monospace advance width per em
FONT_SIZE = round((WIDTH / COLS) / CHAR_ASPECT, 2)
HEIGHT = 440


LOCAL_CONTRAST = 1.2  # how hard to lift skin/eye/nose detail out of a flat face
GAMMA = 0.85


def load_grid(path: str) -> list[str]:
    img = Image.open(path).convert("RGBA")
    gray = np.asarray(img.convert("L")).astype(np.float32) / 255.0
    alpha = np.asarray(img.split()[-1]).astype(np.float32) / 255.0

    ink = alpha * (1.0 - gray)
    if ink.max() <= 0:
        raise SystemExit("no ink found — is the portrait grayscale with a light background?")

    ys, xs = np.where(alpha > 0.35)
    if len(xs):
        ink = ink[ys.min(): ys.max() + 1, xs.min(): xs.max() + 1]

    h, w = ink.shape
    if not BLOCKS:
        # A face is mostly one tone, so a global stretch leaves it blank. Boost
        # local contrast against a broad blur to bring out eyes, nose and beard.
        blur = Image.fromarray((np.clip(ink, 0, 1) * 255).astype(np.uint8)).filter(
            ImageFilter.BoxBlur(max(1, int(max(h, w) * 0.04)))
        )
        ink = np.clip(ink + LOCAL_CONTRAST * (ink - np.asarray(blur).astype(np.float32) / 255.0), 0, 1)
        ink = ink ** GAMMA

    rows = max(1, int(round(COLS * (h / w) * 0.5)))
    cell = np.asarray(
        Image.fromarray((np.clip(ink, 0, 1) * 255).astype(np.uint8)).resize((COLS, rows), Image.BOX)
    ).astype(np.float32) / 255.0

    threshold = 0.16 if BLOCKS else 0.10
    lines = []
    for row in cell:
        chars = []
        for v in row:
            chars.append(
                " " if v < threshold else RAMP[min(len(RAMP) - 1, int(v * (len(RAMP) - 1) + 0.5))]
            )
        lines.append("".join(chars).rstrip())
    return lines


def escape(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def main() -> None:
    lines = load_grid(SRC)
    lines = [ln for ln in lines if ln.strip()] or [" "]

    block_h = len(lines) * CELL_H
    y0 = (HEIGHT - block_h) / 2 + CELL_H * 0.8

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="ASCII portrait of Sarath Sasi">',
        "<style>",
        f"  .bg{{fill:{BG}}}",
        '  text.mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace;'
        f"font-size:{FONT_SIZE}px;fill:{INK};white-space:pre}}",
        "  .r{opacity:0;animation:print .16s steps(1,end) forwards}",
        "  @keyframes print{to{opacity:1}}",
        "  .cursor{animation:blink 1s steps(1,end) 4}",
        "  @keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}",
        "</style>",
        f'<rect class="bg" width="{WIDTH}" height="{HEIGHT}" rx="10"/>',
    ]

    for i, line in enumerate(lines):
        delay = 0.35 + i * 0.035
        y = y0 + i * CELL_H
        out.append(
            f'<text class="mono r" xml:space="preserve" x="10" y="{y:.1f}" '
            f'style="animation-delay:{delay:.2f}s">{escape(line)}</text>'
        )

    # A single cursor block that blinks a few times, then stops.
    cursor_delay = 0.35 + len(lines) * 0.035 + 0.1
    out.append(
        f'<rect class="cursor" x="10" y="{y0 + len(lines) * CELL_H - CELL_H + 1:.1f}" '
        f'width="{FONT_SIZE * CHAR_ASPECT:.1f}" height="{CELL_H - 1:.1f}" fill="{INK}" '
        f'opacity="0" style="animation-delay:{cursor_delay:.2f}s"/>'
    )
    out.append("</svg>")

    with open(DST, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")

    print("\n".join(lines))
    print(f"\nwrote {DST} ({len(lines)} rows x {COLS} cols)")


if __name__ == "__main__":
    main()
