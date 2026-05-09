# Design Rules — Hard Constraints

> These are not suggestions. These are laws. Violating any banned item is a hard fail.

## Banned Aesthetics

### Glassmorphism
- `backdrop-filter: blur()` — banned except in `toxic-digital` mode for specific glitch effects
- Frosted glass cards — never
- Translucent overlays with blur — never
- Rationale: this is a 2020 Dribbble trend that says nothing about content

### Bento Grids
- Equal-sized card grids — never
- "Bento box" layouts — never
- Dashboard card mosaics — never
- Rationale: this is the visual language of startup mediocrity

### Startup Gradients
- Purple → blue gradients — never
- Pink → orange gradients — never
- Any gradient that looks like a SaaS landing page — never
- Rationale: gradients should serve emotion, not brand guidelines

### Giant Rounded Corners
- `border-radius > 4px` requires written justification
- Fully rounded pills (`border-radius: 9999px`) — banned
- Soft, friendly rounded everything — banned
- Rationale: roundness = friendliness = corporate safety. We are not safe.

### Fake Premium UI
- Drop shadows that don't exist in print — banned
- Elevation systems (Material Design shadows) — banned
- "Depth" created with shadows alone — banned
- Rationale: if it can't be printed on paper, it's fake

### Generic SaaS Patterns
- Hero sections with gradient backgrounds — banned
- Feature grids with icons — banned
- Testimonial carousels — banned
- Pricing tables with three tiers — banned
- "Trusted by" logo bars — banned
- Rationale: these patterns optimize for conversion, not truth

## Allowed Aesthetics

### Editorial Minimalism
- Swiss International Style grids
- Asymmetric layouts with intentional tension
- White space as structural element, not emptiness
- Typography as the primary visual element

### Archive Systems
- Library catalog aesthetics
- Index cards, file folders, tabbed organization
- Monospace data presentation
- Dewey decimal, ISBN, archival numbering

### Brutal Typography
- Oversized type as hero element
- Tight leading for tension
- Mixed typefaces for contrast
- Type that dominates the viewport

### Textured Surfaces
- Halftone patterns
- Scanlines
- Ink bleed effects
- Paper grain and noise
- CRT distortion
- Scanned document artifacts

### Filesystem UI
- Tree views as navigation
- Terminal-style data presentation
- Path-based breadcrumbs
- Raw, unstyled data tables

## Layout Philosophy

### Asymmetry Over Symmetry
- Perfect symmetry is for spreadsheets
- Interfaces should breathe unevenly
- Use 5/7, 3/8, 2/5 ratios instead of 50/50
- Offset elements intentionally — if it looks "slightly wrong," it's probably right

### Grid as Skeleton, Not Cage
- Grids organize, they don't constrain
- Break the grid intentionally — but only after establishing it
- Invisible grid > visible grid
- The user should feel order without seeing lines

### Density Is Honest
- Don't pad content to fill space
- Dense interfaces are fine if the density is functional
- White space should serve hierarchy, not hide emptiness
- Terminal interfaces are dense and beautiful — learn from them

## Typography Philosophy

### Type Is the Interface
- If you remove all color and texture, type should still carry the design
- One dominant type element per screen — everything else supports it
- Hierarchy: dominant → supporting → functional. Nothing else.
- Size contrast should be extreme, not incremental

### Font Choices Matter
- System fonts are fine when used intentionally
- Display fonts should be distinctive, not decorative
- Monospace for data, serif for editorial, sans for UI — mix with purpose
- Never use a font because it's "popular." Use it because it serves the mode.

### Leading and Tracking
- Tight leading for tension and urgency
- Loose leading for breathing room and editorial calm
- Tracking (letter-spacing) should be intentional — never default
- ALL CAPS needs tight tracking to feel authoritative, not spaced out to feel "modern"

## Texture Philosophy

### Texture Is Subliminal
- Texture should be felt, not seen
- If the user says "nice texture," you've gone too far
- Texture operates at the edge of perception
- Layer multiple subtle textures rather than one obvious one

### Digital Should Feel Physical
- Screens are physical objects — acknowledge this
- Print artifacts (halftone, ink bleed, registration marks) connect digital to physical
- Scan artifacts (scanlines, moiré, dust) add authenticity
- Noise and grain prevent the sterility of pure digital

### Texture Serves Emotion
- `archive-system` → paper grain, index card texture, stamp marks
- `sick-pink-panic` → high-contrast halftone, posterization
- `brutal-type` → ink bleed, rough edges, print imperfection
- `filesystem-calm` → terminal scanlines, CRT phosphor glow
- `toxic-digital` → glitch, corruption, signal degradation
- `editorial-minimal` → subtle paper texture, almost invisible grain

## Motion Philosophy

### Motion Is Functional
- Motion should guide attention, not celebrate actions
- No confetti, no bounce, no "delight" animations
- Transitions should be fast (150-300ms) and direct
- Easing: ease-out for entrances, ease-in for exits — nothing custom without reason

### Motion Has Weight
- Heavy elements move slowly
- Light elements move quickly
- Type should not bounce — it should arrive
- Pages should not slide — they should appear

### Motion Is Rare
- Most interfaces need zero animation
- Animate only when it solves a spatial problem
- If you're animating to make something "feel alive," your design is dead
- The best animation is the one you don't notice

## Spacing Rules

### Base Unit: 4px
- All spacing should be multiples of 4px
- Exceptions require justification
- This is not a design system token — it's a practical constraint

### Asymmetric Spacing
- Don't use the same padding everywhere
- Top/bottom can differ from left/right
- Section gaps should vary — not every gap is `2rem`
- Tight clusters, wide separations — create rhythm

### Density Zones
- Data-dense areas: 4-8px gaps
- Content areas: 16-24px gaps
- Section breaks: 48-96px gaps
- Don't normalize — let density vary

## Color Philosophy

### Color Serves Emotion
- Color palettes are defined per emotional mode in `taste/taste-system.md`
- Never add color for decoration
- If removing color breaks the design, the design is too dependent on it
- Monochrome is a valid and powerful choice

### Limited Palettes
- Maximum 3 colors per screen (excluding black, white, grays)
- One dominant color, one accent, one warning/error
- Grays are not neutral — warm gray vs cool gray changes everything

### High Contrast Is Default
- Text should be readable without effort
- Contrast ratios should exceed WCAG AA at minimum
- High contrast is not just accessible — it's visually powerful

## Anti-Slop Rules

### No Placeholder Content
- No "Lorem ipsum" — write real content or mark as TBD with context
- No placeholder images — use solid colors or texture fills
- No "Coming soon" — ship it or don't show it

### No Debug Artifacts
- No `console.log` in production code
- No `border: 1px solid red` debugging outlines left in
- No `TODO:` comments without a ticket reference
- No commented-out code blocks

### No Generic Patterns
- No `className="flex items-center justify-center"` without purpose
- No copy-pasted component structures
- No "I'll refactor this later" — write it right the first time
- No AI-generated component names like `Component1`, `Widget2`

### No Fake Data
- No fake user names, avatars, or testimonials
- No fake statistics or metrics
- No fake "5000+ happy customers" — this is dishonest design

### Intentional Everything
- Every element exists for a reason
- If you can't explain why something is there, remove it
- "It looks nice" is not a reason
- "The mode requires it" is a reason
