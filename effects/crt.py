#!/usr/bin/env python3
"""crt.py — Simulate CRT monitor display with phosphor glow and curvature.

Usage:
    python crt.py input.png output.png [--scanline-opacity 0.1] [--glow 2] [--curvature 0]

Full CRT simulation: scanlines, phosphor glow, optional barrel distortion.
Used for toxic-digital and filesystem-calm emotional modes.
"""

import argparse
import math
import sys
from pathlib import Path

try:
    from PIL import Image, ImageFilter
except ImportError:
    print("Error: Pillow is required. Install with: pip install Pillow", file=sys.stderr)
    sys.exit(1)


def crt(image: Image.Image, scanline_opacity: float = 0.1, glow: int = 2, curvature: float = 0) -> Image.Image:
    """Apply CRT monitor effect.

    Args:
        image: Input PIL Image.
        scanline_opacity: Scanline darkness 0.0-1.0 (default: 0.1).
        glow: Phosphor glow radius in pixels (default: 2). 0 = no glow.
        curvature: Barrel distortion strength 0.0-1.0 (default: 0 = flat).

    Returns:
        New PIL Image with CRT effect applied.
    """
    result = image.convert("RGB")
    w, h = result.size

    # Phosphor glow
    if glow > 0:
        blurred = result.filter(ImageFilter.GaussianBlur(radius=glow))
        # Blend: original + glow
        for y in range(h):
            for x in range(w):
                r1, g1, b1 = result.getpixel((x, y))
                r2, g2, b2 = blurred.getpixel((x, y))
                result.putpixel((x, y), (
                    min(255, int(r1 * 0.7 + r2 * 0.3)),
                    min(255, int(g1 * 0.7 + g2 * 0.3)),
                    min(255, int(b1 * 0.7 + b2 * 0.3)),
                ))

    # Scanlines
    for y in range(0, h, 2):
        for x in range(w):
            r, g, b = result.getpixel((x, y))
            factor = 1 - scanline_opacity
            result.putpixel((x, y), (int(r * factor), int(g * factor), int(b * factor)))

    # Barrel distortion (simplified — only if curvature > 0)
    if curvature > 0:
        src = result.copy()
        cx, cy = w / 2, h / 2
        max_r = math.sqrt(cx * cx + cy * cy)

        for y in range(h):
            for x in range(w):
                dx = (x - cx) / cx
                dy = (y - cy) / cy
                r = math.sqrt(dx * dx + dy * dy)

                if r > 1:
                    result.putpixel((x, y), (0, 0, 0))
                    continue

                # Barrel distortion formula
                factor = 1 + curvature * r * r
                sx = int(cx + dx * cx / factor)
                sy = int(cy + dy * cy / factor)

                if 0 <= sx < w and 0 <= sy < h:
                    result.putpixel((x, y), src.getpixel((sx, sy)))
                else:
                    result.putpixel((x, y), (0, 0, 0))

    return result


def main():
    parser = argparse.ArgumentParser(description="Apply CRT monitor effect to an image.")
    parser.add_argument("input", type=Path, help="Input image path")
    parser.add_argument("output", type=Path, help="Output image path")
    parser.add_argument("--scanline-opacity", type=float, default=0.1, help="Scanline darkness 0.0-1.0 (default: 0.1)")
    parser.add_argument("--glow", type=int, default=2, help="Phosphor glow radius (default: 2, 0=none)")
    parser.add_argument("--curvature", type=float, default=0, help="Barrel distortion strength 0.0-1.0 (default: 0)")

    args = parser.parse_args()

    if not args.input.exists():
        print(f"Error: Input file not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    img = Image.open(args.input)
    result = crt(img, scanline_opacity=args.scanline_opacity, glow=args.glow, curvature=args.curvature)
    result.save(args.output)
    print(f"CRT effect saved to {args.output} (scanlines={args.scanline_opacity}, glow={args.glow}, curvature={args.curvature})")


if __name__ == "__main__":
    main()
