# Font Policy

> Type is the interface. Font choice is a value statement.

## Allowed Typefaces

### Display / Headlines
| Font | Weight | Use | Mode |
|------|--------|-----|------|
| Bebas Neue | Regular | Shouting, posters | sick-pink-panic, brutal-type |
| Anton | Regular | Maximum impact | brutal-type |
| Oswald | 400-700 | Condensed authority | brutal-type |
| Playfair Display | 400-900 | Editorial elegance | editorial-minimal |
| Space Mono | Regular | Typewriter authority | archive-system |

### Body / Reading
| Font | Weight | Use | Mode |
|------|--------|-----|------|
| Source Serif 4 | 400-700 | Editorial readability | editorial-minimal, archive-system |
| Literata | 400-700 | Warm, readable serif | editorial-minimal |
| Inter | 400-600 | Neutral, invisible | sick-pink-panic, editorial-minimal |

### Monospace / Data
| Font | Weight | Use | Mode |
|------|--------|-----|------|
| JetBrains Mono | 400-700 | Terminal, data | filesystem-calm |
| Fira Code | 400-700 | Code, terminal | filesystem-calm |
| Cascadia Code | 400-700 | Terminal alternative | filesystem-calm |
| Share Tech Mono | Regular | Retro terminal | toxic-digital |
| VT323 | Regular | Pixel terminal | toxic-digital |

## Pairing Rules

### archive-system
- Headlines: Space Mono (typewriter authority)
- Body: Source Serif 4 (editorial readability)
- Metadata: JetBrains Mono (data precision)

### sick-pink-panic
- Headlines: Bebas Neue (shout)
- Body: Inter (neutral, gets out of the way)
- Labels: Space Mono (technical urgency)

### brutal-type
- Headlines: Bebas Neue or Anton (heavy, condensed)
- Body: Source Serif 4 or Literata (readable with character)
- Accent: Space Mono (data, code, metadata)

### filesystem-calm
- Everything: JetBrains Mono or Fira Code (one family)
- Sizes: 12px (metadata), 14px (body), 16px (headers)

### toxic-digital
- Headlines: Share Tech Mono or VT323 (terminal with attitude)
- Body: Space Mono (readable but digital)

### editorial-minimal
- Headlines: Playfair Display (editorial serif with presence)
- Body: Source Serif 4 or Literata (readable, warm)
- Metadata: Inter (clean, invisible)

## Scale Rules

### Extreme Hierarchy (brutal-type, sick-pink-panic)
- Headline: 48-96px
- Subhead: 18-24px
- Body: 14-16px
- Metadata: 11-12px
- Ratio: 3x-6x between headline and body

### Editorial Scale (editorial-minimal)
- Use modular scale: 1.25 or 1.333 ratio
- H1: 2.488rem (≈40px)
- H2: 2.074rem (≈33px)
- H3: 1.728rem (≈28px)
- Body: 1rem (16px)
- Small: 0.833rem (≈13px)

### Terminal Scale (filesystem-calm)
- Headers: 16px
- Body: 14px
- Metadata: 12px
- No dramatic scaling — structure comes from layout, not size

## Loading Strategy

1. **System fonts first.** Use font-family fallbacks that work without web fonts.
2. **Self-host when possible.** Don't depend on Google Fonts for production.
3. **Preload critical fonts.** Only the headline font needs to load before render.
4. **FOIT over FOUT.** Flash of invisible text is better than flash of wrong text for display fonts.

## Banned Fonts

- Comic Sans (obvious)
- Poppins (startup default)
- Roboto (Android default, too generic)
- Montserrat (startup alternative to Poppins, equally generic)
- Any font with "UI" or "Pro" in the name (corporate)
- Decorative/script fonts (unless the mode specifically calls for it)
