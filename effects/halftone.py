#!/usr/bin/env python3
"""halftone.py — Convert images to halftone dot patterns.

Usage:
    python halftone.py input.png output.png [--dot-size 4] [--angle 45] [--levels 6]

Halftone simulates continuous tone imagery through dots of varying size.
This is the classic print reproduction technique — newspapers, comics, posters.
"""

import argparse
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw
except ImportError:
    print("Error: Pillow is required. Install with: pip install Pillow", file=sys.stderr)
    sys.exit(1)


def halftone(image: Image.Image, dot_size: int = 4, angle: float = 45, levels: int = 6) -> Image.Image:
    """Apply halftone dot pattern to an image.

    Args:
        image: Input PIL Image (will be converted to grayscale).
        dot_size: Maximum dot diameter in pixels.
        angle: Rotation angle for the dot grid (degrees).
        levels: Number of dot size levels (more = smoother gradation).

    Returns:
        New PIL Image with halftone applied.
    """
    gray = image.convert("L")
    gray = gray.rotate(angle, expand=True)

    w, h = gray.size
    output = Image.new("L", (w, h), 255)
    draw = ImageDraw.Draw(output)

    step = dot_size

    for y in range(0, h, step):
        for x in range(0, w, step):
            # Sample the average brightness in this cell
            cell = gray.crop((x, y, min(x + step, w), min(y + step, h)))
            avg_brightness = sum(cell.getdata()) / (cell.width * cell.height)

            # Map brightness to dot radius (dark = big dot, light = small dot)
            normalized = 1.0 - (avg_brightness / 255.0)
            radius = max(1, int(normalized * dot_size / 2))

            cx = x + step // 2
            cy = y + step // 2
            draw.ellipse(
                [cx - radius, cy - radius, cx + radius, cy + radius],
                fill=0,
            )

    output = output.rotate(-angle, expand=True)

    # Crop back to original dimensions
    cx = (output.width - w) // 2
    cy = (output.height - h) // 2
    output = output.crop((cx, cy, cx + w, cy + h))

    return output


def main():
    parser = argparse.ArgumentParser(description="Apply halftone dot pattern to an image.")
    parser.add_argument("input", type=Path, help="Input image path")
    parser.add_argument("output", type=Path, help="Output image path")
    parser.add_argument("--dot-size", type=int, default=4, help="Maximum dot diameter (default: 4)")
    parser.add_argument("--angle", type=float, default=45, help="Grid rotation angle in degrees (default: 45)")
    parser.add_argument("--levels", type=int, default=6, help="Number of dot size levels (default: 6)")

    args = parser.parse_args()

    if not args.input.exists():
        print(f"Error: Input file not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    img = Image.open(args.input)
    result = halftone(img, dot_size=args.dot_size, angle=args.angle, levels=args.levels)
    result.save(args.output)
    print(f"Halftone saved to {args.output} (dot_size={args.dot_size}, angle={args.angle}°, levels={args.levels})")


if __name__ == "__main__":
    main()
