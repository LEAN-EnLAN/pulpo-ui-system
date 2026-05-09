#!/usr/bin/env python3
"""archive_noise.py — Add paper grain and archive-age noise to images.

Usage:
    python archive_noise.py input.png output.png [--grain 0.08] [--yellow 0.03] [--spots 5]

Simulates the look of aged paper: grain, slight yellowing, and random age spots.
Used for archive-system emotional mode.
"""

import argparse
import random
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw
except ImportError:
    print("Error: Pillow is required. Install with: pip install Pillow", file=sys.stderr)
    sys.exit(1)


def archive_noise(image: Image.Image, grain: float = 0.08, yellow: float = 0.03, spots: int = 5) -> Image.Image:
    """Add paper grain and archive-age noise.

    Args:
        image: Input PIL Image.
        grain: Grain intensity 0.0-1.0 (default: 0.08).
        yellow: Yellowing intensity 0.0-1.0 (default: 0.03).
        spots: Number of random age spots (default: 5).

    Returns:
        New PIL Image with archive noise applied.
    """
    result = image.convert("RGB")
    w, h = result.size

    # Apply grain and yellowing
    for y in range(h):
        for x in range(w):
            r, g, b = result.getpixel((x, y))

            # Grain: random noise
            noise = random.uniform(-1, 1) * grain * 255
            r = max(0, min(255, r + noise))
            g = max(0, min(255, g + noise))
            b = max(0, min(255, b + noise))

            # Yellowing: shift blue toward yellow
            b = b * (1 - yellow)
            r = min(255, r + b * yellow * 0.5)
            g = min(255, g + b * yellow * 0.3)

            result.putpixel((x, y), (int(r), int(g), int(b)))

    # Add age spots
    draw = ImageDraw.Draw(result)
    for _ in range(spots):
        sx = random.randint(0, w - 1)
        sy = random.randint(0, h - 1)
        sr = random.randint(2, 15)
        brightness = random.randint(180, 230)
        alpha = random.randint(20, 60)
        # Draw a soft spot
        for r in range(sr, 0, -1):
            spot_alpha = alpha * (r / sr)
            spot_color = (brightness, brightness - 10, brightness - 20)
            draw.ellipse(
                [sx - r, sy - r, sx + r, sy + r],
                fill=spot_color,
            )

    return result


def main():
    parser = argparse.ArgumentParser(description="Add paper grain and archive-age noise to images.")
    parser.add_argument("input", type=Path, help="Input image path")
    parser.add_argument("output", type=Path, help="Output image path")
    parser.add_argument("--grain", type=float, default=0.08, help="Grain intensity 0.0-1.0 (default: 0.08)")
    parser.add_argument("--yellow", type=float, default=0.03, help="Yellowing intensity 0.0-1.0 (default: 0.03)")
    parser.add_argument("--spots", type=int, default=5, help="Number of age spots (default: 5)")

    args = parser.parse_args()

    if not args.input.exists():
        print(f"Error: Input file not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    img = Image.open(args.input)
    result = archive_noise(img, grain=args.grain, yellow=args.yellow, spots=args.spots)
    result.save(args.output)
    print(f"Archive noise saved to {args.output} (grain={args.grain}, yellow={args.yellow}, spots={args.spots})")


if __name__ == "__main__":
    main()
