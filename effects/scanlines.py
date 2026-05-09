#!/usr/bin/env python3
"""scanlines.py — Add CRT/monitor scanline overlay to images.

Usage:
    python scanlines.py input.png output.png [--spacing 3] [--opacity 0.15] [--color 0,0,0]

Scanlines simulate the horizontal line pattern of CRT displays.
Used for toxic-digital and filesystem-calm emotional modes.
"""

import argparse
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("Error: Pillow is required. Install with: pip install Pillow", file=sys.stderr)
    sys.exit(1)


def scanlines(image: Image.Image, spacing: int = 3, opacity: float = 0.15, color: tuple = (0, 0, 0)) -> Image.Image:
    """Add scanline overlay to an image.

    Args:
        image: Input PIL Image.
        spacing: Pixels between scanlines (default: 3).
        opacity: Scanline darkness 0.0-1.0 (default: 0.15).
        color: RGB tuple for scanline color (default: black).

    Returns:
        New PIL Image with scanlines applied.
    """
    result = image.copy()
    w, h = result.size

    alpha = int(opacity * 255)

    for y in range(0, h, spacing):
        for x in range(w):
            r, g, b = result.getpixel((x, y))[:3]
            result.putpixel((x, y), (
                int(r * (1 - opacity) + color[0] * opacity),
                int(g * (1 - opacity) + color[1] * opacity),
                int(b * (1 - opacity) + color[2] * opacity),
            ))

    return result


def main():
    parser = argparse.ArgumentParser(description="Add CRT scanline overlay to an image.")
    parser.add_argument("input", type=Path, help="Input image path")
    parser.add_argument("output", type=Path, help="Output image path")
    parser.add_argument("--spacing", type=int, default=3, help="Pixels between scanlines (default: 3)")
    parser.add_argument("--opacity", type=float, default=0.15, help="Scanline darkness 0.0-1.0 (default: 0.15)")
    parser.add_argument("--color", type=str, default="0,0,0", help="RGB color as comma-separated values (default: 0,0,0)")

    args = parser.parse_args()

    if not args.input.exists():
        print(f"Error: Input file not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    try:
        color = tuple(int(c) for c in args.color.split(","))
        if len(color) != 3:
            raise ValueError
    except ValueError:
        print("Error: --color must be three comma-separated integers (e.g., 0,0,0)", file=sys.stderr)
        sys.exit(1)

    img = Image.open(args.input)
    result = scanlines(img, spacing=args.spacing, opacity=args.opacity, color=color)
    result.save(args.output)
    print(f"Scanlines saved to {args.output} (spacing={args.spacing}, opacity={args.opacity}, color={color})")


if __name__ == "__main__":
    main()
