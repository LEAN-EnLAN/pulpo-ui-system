# Texture System

> Texture is subliminal. It should be felt, not seen. Layer multiple subtle textures rather than one obvious one.

## Texture Layers

### Layer 1: Paper Grain
- **Opacity**: 3-8%
- **Purpose**: Prevents digital sterility
- **Application**: Full-page overlay, multiply blend mode
- **Mode pairing**: editorial-minimal (3%), archive-system (8%)
- **Generation**: `archive_noise.py --grain 0.03 --yellow 0.02`

### Layer 2: Halftone
- **Dot size**: 2-6px
- **Angle**: 45° (standard) or 15° (for variation)
- **Purpose**: Print reproduction aesthetic
- **Application**: Image processing, not full-page
- **Mode pairing**: sick-pink-panic (large dots, high contrast), archive-system (small dots, subtle)
- **Generation**: `halftone.py --dot-size 4 --angle 45`

### Layer 3: Scanlines
- **Spacing**: 2-4px
- **Opacity**: 3-8%
- **Purpose**: CRT/digital authenticity
- **Application**: Full-page overlay or terminal areas
- **Mode pairing**: filesystem-calm (3%, green tint), toxic-digital (8%, full intensity)
- **Generation**: `scanlines.py --spacing 3 --opacity 0.05`

### Layer 4: Ink Bleed
- **Radius**: 1-3px
- **Purpose**: Print imperfection on type
- **Application**: Headlines and display type only
- **Mode pairing**: brutal-type (radius 2), archive-system (radius 1)
- **Generation**: `ink_bleed.py --radius 2 --threshold 128`

### Layer 5: Noise
- **Intensity**: 2-5%
- **Purpose**: Analog warmth
- **Application**: Full-page overlay, overlay blend mode
- **Mode pairing**: All modes at varying intensity
- **Generation**: `archive_noise.py --grain 0.05 --yellow 0`

### Layer 6: CRT Effects
- **Components**: Scanlines + phosphor glow + optional curvature
- **Purpose**: Digital decay aesthetic
- **Application**: Full-page or specific elements
- **Mode pairing**: toxic-digital (full effect), filesystem-calm (scanlines only)
- **Generation**: `crt.py --scanline-opacity 0.1 --glow 2`

### Layer 7: Sticker/Misregistration
- **Offset**: 1-3px per channel
- **Purpose**: Print imperfection, poster aesthetic
- **Application**: Images and graphics
- **Mode pairing**: sick-pink-panic (high offset), brutal-type (low offset)
- **Generation**: `sticker_texture.py --offset 2 --border 4`

### Layer 8: Posterization
- **Levels**: 3-6 colors
- **Purpose**: Reduced color palette, poster effect
- **Application**: Images only
- **Mode pairing**: sick-pink-panic (4 levels, custom palette), brutal-type (3 levels, B&W)
- **Generation**: `posterize.py --levels 4 --palette ff006e,000000,ffffff`

## Application Rules

1. **Maximum 3 layers per element.** More than 3 and it becomes noise.
2. **Opacity compounds.** Two 5% layers ≠ 10% — they interact. Test the result.
3. **Texture serves mode.** Don't apply texture because it looks cool. Apply it because the mode requires it.
4. **Type gets ink bleed, images get halftone, pages get grain.** Match texture to content type.
5. **Test in grayscale.** If texture disappears in grayscale, it's too subtle. If it dominates, it's too strong.

## CSS Texture Equivalents

When you can't run Python scripts, use CSS:

```css
/* Paper grain */
.paper-grain {
  background-image: url("data:image/svg+xml,...noise-svg...");
  background-blend-mode: multiply;
  opacity: 0.05;
}

/* Scanlines */
.scanlines {
  background: repeating-linear-gradient(
    0deg,
    transparent,
    transparent 2px,
    rgba(0, 0, 0, 0.05) 2px,
    rgba(0, 0, 0, 0.05) 4px
  );
}

/* Halftone pattern */
.halftone {
  background-image: radial-gradient(circle, #000 1px, transparent 1px);
  background-size: 4px 4px;
}
```
