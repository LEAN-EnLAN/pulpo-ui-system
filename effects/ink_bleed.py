#!/usr/bin/env python3
"""ink_bleed.py — Simulate ink bleeding into paper on text/graphics.

Usage:
    python ink_bleed.py input.png output.png [--radius 2] [--threshold 128] [--jitter 1]

Ink bleed simulates the effect of ink spreading on absorbent paper.
Edges become slightly rough and fuzzy, like newspaper print or cheap photocopies.
Used for brutal-type and archive-system emotional modes.
"""

import argparse
import random
import sys
from pathlib import Path

try:
    from PIL import Image, ImageFilter
except ImportError:
    print("Error: Pillow is required. Install with: pip install Pillow", file=sys.stderr)
    sys.exit(1)


def ink_bleed(image: Image.Image, radius: int = 2, threshold: int = 128, jitter: int = 1) -> Image.Image:
    """Simulate ink bleeding into paper.

    Args:
        image: Input PIL Image (converted to grayscale for processing).
        radius: Blur radius for the bleed effect (default: 2).
        threshold: Brightness threshold for what counts as "ink" (default: 128).
        jitter: Maximum pixel displacement for edge roughness (default: 1).

    Returns:
        New PIL Image with ink bleed applied.
    """
    gray = image.convert("L")
    w, h = gray.size

    # Create a blurred version (the "bleed")
    blurred = gray.filter(ImageFilter.GaussianBlur(radius=radius))

    # Create output by combining original with bleed
    result = Image.new("L", (w, h))

    for y in range(h):
        for x in range(w):
            orig = gray.getpixel((x, y))
            bleed = blurred.getpixel((x, y))

            # If pixel is dark (ink), apply bleed
            if orig < threshold:
                # Mix original with bleed, weighted by darkness
                weight = 1.0 - (orig / 255.0)
                value = int(orig * (1 - weight * 0.5) + bleed * weight * 0.5)

                # Add slight jitter to edges
                if jitter > 0 and abs(orig - bleed) > 20:
                    jx = random.randint(-jitter, jitter)
                    jy = random.randint(-jitter, jitter)
                    nx, ny = max(0, min(w - 1, x + jx)), max(0, min(h - 1, y + jy))
                    value = min(value, gray.getpixel((nx, ny)))

                result.putpixel((x, y), value)
            else:
                result.putpixel((x, y), orig)

    return result


def main():
    parser = argparse.ArgumentParser(description="Simulate ink bleeding into paper.")
    parser.add_argument("input", type=Path, help="Input image path")
    parser.add_argument("output", type=Path, help="Output image path")
    parser.add_argument("--radius", type=int, default=2, help="Blur radius for bleed (default: 2)")
    parser.add_argument("--threshold", type=int, default=128, help="Brightness threshold for ink (default: 128)")
    parser.add_argument("--jitter", type=int, default=1, help="Edge roughness in pixels (default: 1)")

    args = parser.parse_args()

    if not args.input.exists():
        print(f"Error: Input file not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    img = Image.open(args.input)
    result = ink_bleed(img, radius=args.radius, threshold=args.threshold, jitter=args.jitter)
    result.save(args.output)
    print(f"Ink bleed saved to {args.output} (radius={args.radius}, threshold={args.threshold}, jitter={args.jitter})")


if __name__ == "__main__":
    main()
