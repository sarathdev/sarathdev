"""Prep the avatar/photo once, before it becomes ASCII art.

Knocks out the studio backdrop by flood-filling inward from the border (so a
graduated grey backdrop is removed, not just one exact colour), feathers the
edge, and writes portrait.png with a transparent background. ascii_to_svg.py
reads that alpha as "is there a subject here".

    python scripts/prep_photo.py [photo.webp] [portrait.png]
"""

from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageFilter

SRC = sys.argv[1] if len(sys.argv) > 1 else "avatar.png"
DST = sys.argv[2] if len(sys.argv) > 2 else "portrait.png"

WORK = 560          # analysis resolution
MAX_SAT = 16        # backdrop is neutral grey
MIN_LUM, MAX_LUM = 135, 230   # hair/suit are darker, the shirt is brighter


def background_mask(rgb: Image.Image) -> np.ndarray:
    small = rgb.resize((WORK, WORK), Image.LANCZOS)
    arr = np.asarray(small).astype(np.float32)

    # A studio backdrop is a light, low-saturation grey that vignettes across
    # the frame, so a single colour distance fails. Neutral + mid-light does
    # catch it, while hair (dark), shirt (near-white) and skin (saturated) miss.
    chroma = arr.max(axis=2) - arr.min(axis=2)
    lum = arr.mean(axis=2)
    candidate = (chroma < MAX_SAT) & (lum > MIN_LUM) & (lum < MAX_LUM)

    # Flood inward from every edge, only through candidate pixels, so the
    # subject's interior is never erased.
    reach = np.zeros_like(candidate)
    reach[0, :] = candidate[0, :]
    reach[-1, :] = candidate[-1, :]
    reach[:, 0] = candidate[:, 0]
    reach[:, -1] = candidate[:, -1]

    while True:
        grown = reach.copy()
        grown[1:, :] |= reach[:-1, :]
        grown[:-1, :] |= reach[1:, :]
        grown[:, 1:] |= reach[:, :-1]
        grown[:, :-1] |= reach[:, 1:]
        grown &= candidate
        if np.array_equal(grown, reach):
            return reach
        reach = grown


def main() -> None:
    img = Image.open(SRC).convert("RGB")
    mask = background_mask(img)

    alpha_small = Image.fromarray(((~mask) * 255).astype(np.uint8), mode="L")
    alpha = alpha_small.resize(img.size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6))

    out = img.convert("RGBA")
    out.putalpha(alpha)
    out.save(DST)

    solid = np.asarray(alpha) > 128
    print(f"wrote {DST} ({img.width}x{img.height}, {solid.mean() * 100:.0f}% subject) from {SRC}")


if __name__ == "__main__":
    main()
