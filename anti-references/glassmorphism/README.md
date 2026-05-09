# Anti-Reference: Glassmorphism

> Frosted glass UI is a 2020 Dribbble trend that says nothing about content.

## What to Avoid

- `backdrop-filter: blur()` on cards and overlays
- Translucent surfaces with blurred backgrounds
- "Frosted glass" navigation bars
- Glass-effect modals and dialogs
- Layered transparency creating depth illusion

## Why This Is Banned

1. **It's decorative, not functional.** Blur doesn't communicate anything. It just looks "modern."

2. **It's inaccessible.** Translucent surfaces reduce contrast and make text harder to read.

3. **It's performance-heavy.** `backdrop-filter` is expensive to render, especially on mobile.

4. **It's temporally bound.** In two years, this will look as dated as skeuomorphism does now.

5. **It can't be printed.** If your UI design can't be reproduced on paper, it's fake.

## The Exception

`toxic-digital` mode may use blur as part of a glitch/corruption aesthetic — but only when it serves the emotional purpose of digital decay, not when it serves "looking modern."

## What to Use Instead

- Solid surfaces with texture (paper grain, noise, halftone)
- Layered opacity without blur
- Physical metaphors (cards, folders, tabs)
- Terminal-style solid backgrounds
- Print-inspired flat surfaces with character
