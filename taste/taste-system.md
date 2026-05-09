# Taste System — Emotional Modes

> Every screen has a mood. Every mood has a visual DNA. Pick one. Commit to it.

## Mode Selection Matrix

| If the interface is... | Use mode |
|------------------------|----------|
| Browsing, cataloging, organizing | `archive-system` |
| Warning, alerting, demanding attention | `sick-pink-panic` |
| Reading, absorbing, confronting | `brutal-type` |
| Navigating, managing, understanding structure | `filesystem-calm` |
| Breaking, corrupting, glitching | `toxic-digital` |
| Presenting, publishing, editorial | `editorial-minimal` |

---

## archive-system

**Emotional Purpose**: Make chaos feel organized. The user should feel like they're holding a library card catalog — everything has a place, even if that place is surprising.

### Colors
- Primary: `#1a1a1a` (near-black ink)
- Secondary: `#f5f0e8` (aged paper)
- Accent: `#c4a35a` (faded gold stamp)
- Data: `#4a4a4a` (typed text)
- Highlight: `#e8d5a3` (highlighter mark)
- Background: `#faf7f0` (warm off-white)

### Typography Pairing
- Headlines: `Space Mono` or `IBM Plex Mono` — typewriter authority
- Body: `Source Serif 4` — editorial readability
- Labels/Metadata: `JetBrains Mono` — data precision
- Numbers: Tabular figures mandatory

### Texture Pairing
- Paper grain overlay at 8% opacity
- Faint stamp marks on section headers
- Index card border treatment (1px solid, slight offset shadow)
- Occasional registration marks in margins

### Layout Tendencies
- Card-based but NOT bento — cards are index cards, not feature tiles
- Dense metadata presentation — every card shows classification, date, ID
- Tabbed navigation that looks like file folder tabs
- Search as primary interaction — prominent, always visible

### Image Treatment
- Desaturated, slightly warm
- Faded photograph aesthetic
- Optional: halftone conversion for consistency
- No full-bleed hero images — images are evidence, not decoration

### UI Behavior
- Hover reveals metadata, not animations
- Click feels like pulling a file card
- Selection is a highlighter mark, not a color shift
- Loading states show "searching index..." not spinners

---

## sick-pink-panic

**Emotional Purpose**: Visceral urgency. The user should feel slightly uncomfortable — like a warning label, a hazard sign, a scream in a quiet room. Impossible to ignore.

### Colors
- Primary: `#ff006e` (hot pink — the star)
- Secondary: `#000000` (absolute black)
- Accent: `#ffffff` (stark white for contrast)
- Warning: `#ffbe0b` (caution yellow)
- Background: `#0a0a0a` (dark room)
- Surface: `#1a1a1a` (barely lighter)

### Typography Pairing
- Headlines: `Bebas Neue` or `Anton` — shout, don't speak
- Body: `Inter` — neutral, gets out of the way
- Labels: `Space Mono` — technical urgency
- Numbers: Oversized, bold, impossible to miss

### Texture Pairing
- High-contrast halftone at 45° angle
- Posterization (reduce to 4-6 colors)
- Rough edges, torn paper effects
- Sticker-like overlays with slight misregistration

### Layout Tendencies
- Asymmetric to the point of discomfort
- One element DOMINATES — everything else is small
- Diagonal or off-axis elements when appropriate
- Overlapping layers that create tension
- No safe margins — elements push to edges

### Image Treatment
- High contrast, posterized
- Pink duotone or pink/black split
- Halftone conversion mandatory
- Crop aggressively — show fragments, not wholes

### UI Behavior
- Buttons should feel like pressing an alarm
- Hover intensifies — color gets brighter, not softer
- Transitions are instant or very fast (100ms)
- No easing — linear or sharp curves only
- Errors are loud and unignorable

---

## brutal-type

**Emotional Purpose**: Typography as weapon. Words should hit the user physically. Reading should feel like being confronted, not invited.

### Colors
- Primary: `#000000` (ink black)
- Secondary: `#ffffff` (paper white)
- Accent: `#cc0000` (red ink — used sparingly, like a stamp)
- Background: `#ffffff` or `#f8f8f8`
- Surface: transparent — type floats on paper
- Gray: `#666666` (secondary text)

### Typography Pairing
- Headlines: `Bebas Neue`, `Anton`, or `Oswald` — heavy, condensed, loud
- Body: `Source Serif 4` or `Literata` — readable but with character
- Accent: `Space Mono` — for data, code, metadata
- Scale: headlines should be 3-5x body size — extreme contrast

### Texture Pairing
- Ink bleed on headlines — edges should feel slightly rough
- Paper texture — subtle, like newsprint
- Occasional misregistration — type slightly offset, like a cheap print
- No digital smoothness — edges should have character

### Layout Tendencies
- Type IS the layout — structure follows the words
- Extreme size hierarchy — one massive element, everything else small
- Tight leading on headlines — letters should almost touch
- Wide margins — type needs breathing room to be loud
- Asymmetric alignment — left-heavy, right-light

### Image Treatment
- Images are secondary to type
- When present: black and white, high contrast
- Type over images — never images over type
- Images should feel printed, not photographed

### UI Behavior
- Type arrives, doesn't animate in
- Hover underlines or changes weight — no color shifts
- Selection is a solid block highlight
- Loading states show type fragments appearing

---

## filesystem-calm

**Emotional Purpose**: Structural clarity. The user should feel like they understand the entire system at a glance. Terminal honesty — no decoration, no lies.

### Colors
- Primary: `#e0e0e0` (terminal foreground)
- Secondary: `#1a1a1a` (terminal background)
- Accent: `#4ec9b0` (terminal green — for active/selected)
- Directory: `#569cd6` (terminal blue)
- File: `#d4d4d4` (terminal gray)
- Executable: `#b5cea8` (terminal light green)
- Error: `#f44747` (terminal red)

### Typography Pairing
- Everything: `JetBrains Mono` or `Fira Code` or `Cascadia Code`
- One typeface family — consistency is the aesthetic
- Sizes: 12px (metadata), 14px (body), 16px (headers)
- No serif, no sans — only monospace

### Texture Pairing
- CRT scanlines at 3% opacity
- Phosphor glow on selected items (very subtle)
- Terminal cursor blink on active input
- No paper texture — this is digital, embrace it

### Layout Tendencies
- Tree views as primary navigation
- Path-based breadcrumbs: `/home/pulpo/projects/`
- Data tables with monospace alignment
- Left-aligned everything — terminal style
- No cards, no shadows, no rounded corners
- Borders are 1px solid lines — like terminal box-drawing characters

### Image Treatment
- Images are rare in this mode
- When present: ASCII art or terminal-style rendering
- Thumbnails should look like file previews, not photos
- Use `ls -la` style metadata presentation

### UI Behavior
- Selection is a solid background color shift — like terminal selection
- Hover shows metadata in a status bar at the bottom
- Navigation feels like `cd` — path changes, view updates
- Loading shows a cursor or progress bar — terminal style
- Errors are text messages, not modals

---

## toxic-digital

**Emotional Purpose**: Digital decay. The user should feel like the interface is alive and slightly malfunctioning — glitch, corruption, signal loss. Beautiful brokenness.

### Colors
- Primary: `#00ff41` (matrix green / phosphor)
- Secondary: `#0a0a0a` (void black)
- Accent: `#ff0040` (error red)
- Glitch: `#00ffff` (cyan channel offset)
- Background: `#050505` (near-void)
- Surface: `#111111` (barely visible)
- Corruption: `#ffff00` (yellow channel bleed)

### Typography Pairing
- Headlines: `Share Tech Mono` or `VT323` — terminal with attitude
- Body: `Space Mono` — readable but digital
- Glitch text: any font with CSS glitch effect
- Numbers: Monospace, with occasional deliberate corruption

### Texture Pairing
- CRT scanlines at 5-8% opacity
- Chromatic aberration (RGB channel offset)
- Signal noise / static overlay
- Data moshing artifacts
- VHS tracking lines
- Pixel sorting on images

### Layout Tendencies
- Intentional misalignment — elements slightly offset
- Overlapping layers that shouldn't overlap
- Broken grid — establish it, then corrupt it
- Glitch elements that appear/disappear
- Data that looks like it's being decoded in real-time

### Image Treatment
- Heavy glitch processing
- Pixel sorting mandatory
- Color channel separation
- Compression artifacts as aesthetic
- Images should look corrupted, not filtered

### UI Behavior
- Elements occasionally flicker or shift
- Hover triggers glitch effects
- Transitions can be jarring — this is intentional
- Loading shows data decoding, not progress bars
- Errors are part of the aesthetic — lean into them

---

## editorial-minimal

**Emotional Purpose**: Restrained power. The user should feel like they're reading a well-designed magazine — every element has purpose, white space is structural, type carries everything.

### Colors
- Primary: `#111111` (ink black)
- Secondary: `#ffffff` (paper white)
- Accent: `#333333` (dark gray — for secondary elements)
- Rule: `#e0e0e0` (hairline rules and dividers)
- Background: `#ffffff`
- Surface: `#fafafa` (barely different from white)
- Accent color: `#cc0000` (editorial red — used once per page)

### Typography Pairing
- Headlines: `Playfair Display` or `Canela` — editorial serif with presence
- Body: `Source Serif 4` or `Literata` — readable, warm
- Metadata: `Inter` or `Helvetica Neue` — clean, invisible
- Numbers: `Tabular figures` in the body font
- Scale: use a modular scale (1.25 or 1.333 ratio)

### Texture Pairing
- Subtle paper texture at 3-5% opacity
- Almost invisible grain — should be felt, not seen
- Occasional hairline rules as structural elements
- No heavy textures — the paper is the texture

### Layout Tendencies
- Swiss International Style grid
- Asymmetric but balanced — tension without chaos
- Large margins — white space is structural
- Type hierarchy is the only hierarchy
- One column for reading, two for comparison
- Images are treated as editorial spreads, not decoration

### Image Treatment
- High quality, editorial photography
- Black and white or muted color
- Full-bleed on spreads, contained in grid on single pages
- Captions are mandatory — images without text are decoration
- Crop for impact, not completeness

### UI Behavior
- Transitions are smooth but fast (200ms ease-out)
- Hover is subtle — underline, slight weight change
- Selection is a thin rule or background shift
- Loading is a simple fade — nothing elaborate
- The interface should feel invisible — content is everything
