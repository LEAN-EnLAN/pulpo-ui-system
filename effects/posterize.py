#!/usr/bin/env python3
"""posterize.py — Reduce image to a limited color palette (poster effect).

Usage:
    python posterize.py input.png output.png [--levels 4] [--palette ff006e,000000,ffffff]

Reduces the number of colors in an image to create a poster-like aesthetic.
Used for sick-pink-panic and brutal-type emotional modes.
"""

import argparse
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("Error: Pillow is required. Install with: pip install Pillow", file=sys.stderr)
    sys.exit(1)


def posterize(image: Image.Image, levels: int = 4, palette: list | None = None) -> Image.Image:
    """Posterize an image to reduced colors.

    Args:
        image: Input PIL Image.
        levels: Number of color levels per channel (default: 4).
        palette: Optional list of hex color strings to quantize to.

    Returns:
        New PIL Image with posterized colors.
    """
    if palette:
        # Convert hex colors to RGB tuples
        rgb_palette = []
        for hex_color in palette:
            hex_color = hex_color.lstrip("#")
            rgb_palette.append(tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4)))

        result = image.convert("RGB")
        w, h = result.size

        for y in range(h):
            for x in range(w):
                r, g, b = result.getpixel((x, y))
                # Find closest color in palette
                closest = min(rgb_palette, key=lambda c: (c[0]-r)**2 + (c[1]-g)**2 + (c[2]-b)**2)
                result.putpixel((x, y), closest)

        return result
    else:
        # Simple per-channel posterization
        return image.convert("RGB").posterize(levels)


def main():
    parser = argparse.ArgumentParser(description="Posterize an image to reduced colors.")
    parser.add_argument("input", type=Path, help="Input image path")
    parser.add_argument("output", type=Path, help="Output image path")
    parser.add_argument("--levels", type=int, default=4, help="Color levels per channel (default: 4)")
    parser.add_argument("--palette", type=str, default=None, help="Comma-separated hex colors (e.g., ff006e,000000,ffffff)")

    args = parser.parse_args()

    if not args.input.exists():
        print(f"Error: Input file not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    palette = None
    if args.palette:
        palette = [c.strip() for c in args.palette.split(",")]

    img = Image.open(args.input)
    result = posterize(img, levels=args.levels, palette=palette)
    result.save(args.output)

    if palette:
        print(f"Posterized to custom palette saved to {args.output} (colors: {', '.join(palette)})")
    else:
        print(f"Posterized to {args.levels} levels per channel, saved to {args.output}")


if __name__ == "__main__":
    main()
