#!/usr/bin/env python3
"""sticker_texture.py — Add sticker-like texture with slight misregistration.

Usage:
    python sticker_texture.py input.png output.png [--offset 2] [--roughness 1] [--border 4]

Simulates the look of printed stickers: slight color misregistration,
rough cut edges, and a white border. Used for sick-pink-panic mode.
"""

import argparse
import random
import sys
from pathlib import Path

try:
    from PIL import Image, ImageFilter, ImageOps
except ImportError:
    print("Error: Pillow is required. Install with: pip install Pillow", file=sys.stderr)
    sys.exit(1)


def sticker_texture(image: Image.Image, offset: int = 2, roughness: int = 1, border: int = 4) -> Image.Image:
    """Add sticker-like texture with misregistration.

    Args:
        image: Input PIL Image.
        offset: Maximum channel offset in pixels for misregistration (default: 2).
        roughness: Edge roughness in pixels (default: 1).
        border: White border width in pixels (default: 4).

    Returns:
        New PIL Image with sticker texture applied.
    """
    rgb = image.convert("RGB")
    w, h = rgb.size

    # Separate channels
    r_channel = rgb.getchannel("R")
    g_channel = rgb.getchannel("G")
    b_channel = rgb.getchannel("B")

    # Apply slight random offset to each channel (misregistration)
    channels = []
    for ch in [r_channel, g_channel, b_channel]:
        ox = random.randint(-offset, offset)
        oy = random.randint(-offset, offset)

        # Create offset version
        shifted = Image.new("L", (w, h), 128)
        shifted.paste(ch, (ox, oy))
        channels.append(shifted)

    # Recombine
    result = Image.merge("RGB", channels)

    # Add edge roughness via slight blur + threshold
    if roughness > 0:
        result = result.filter(ImageFilter.GaussianBlur(radius=roughness * 0.5))

    # Add white border
    if border > 0:
        # Create mask from image alpha or luminance
        gray = result.convert("L")
        mask = gray.point(lambda x: 255 if x > 20 else 0)

        # Expand mask slightly for border
        bordered = Image.new("RGB", (w + border * 2, h + border * 2), (255, 255, 255))
        bordered.paste(result, (border, border), mask)
        result = bordered

    return result


def main():
    parser = argparse.ArgumentParser(description="Add sticker-like texture with misregistration.")
    parser.add_argument("input", type=Path, help="Input image path")
    parser.add_argument("output", type=Path, help="Output image path")
    parser.add_argument("--offset", type=int, default=2, help="Channel misregistration in pixels (default: 2)")
    parser.add_argument("--roughness", type=int, default=1, help="Edge roughness in pixels (default: 1)")
    parser.add_argument("--border", type=int, default=4, help="White border width in pixels (default: 4)")

    args = parser.parse_args()

    if not args.input.exists():
        print(f"Error: Input file not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    img = Image.open(args.input)
    result = sticker_texture(img, offset=args.offset, roughness=args.roughness, border=args.border)
    result.save(args.output)
    print(f"Sticker texture saved to {args.output} (offset={args.offset}, roughness={args.roughness}, border={args.border})")


if __name__ == "__main__":
    main()
