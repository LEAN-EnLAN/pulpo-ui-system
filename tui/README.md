# TUI — Terminal User Interface

> A terminal interface for browsing, editing, and managing pulpo-ui-system.

## Scope

The TUI will provide terminal-native access to the entire pulpo-ui-system:

### Browse
- Navigate the repo structure as a file tree
- Preview markdown files with rendered output
- Browse references and anti-references by category
- View taste mode specifications

### Edit
- Edit markdown files in-place
- Quick-edit mode for adding new references
- Template-based creation for new entries
- Git staging and commit from within TUI

### Effects
- Run effect scripts on images
- Preview before/after
- Batch processing
- Parameter adjustment with sliders

### Sync
- Pull from GitHub (ff-only)
- Stage, commit, and push
- View recent commits
- Check sync status

### Taste Modes
- Browse all six emotional modes
- View color palettes, typography, textures
- Preview mode combinations
- Export mode configuration

## Technical Approach

### Option A: Textual (Python)
- Rich UI components
- Good for image preview
- Python ecosystem for effects
- Cross-platform

### Option B: Bubbletea (Go)
- Fast, native terminal feel
- Great for file browsing
- Static binary distribution
- Steeper learning curve

### Option C: Custom (Shell + fzf + bat)
- Minimal dependencies
- Uses existing terminal tools
- Fast but limited UI
- Good for power users

## Recommended: Textual (Python)

Rationale:
- Effects are already Python (Pillow)
- Can integrate effect scripts directly
- Rich component library for file browsing
- Markdown rendering built-in
- Image preview possible

## Planned Screens

```
┌─────────────────────────────────────────────┐
│ pulpo-ui-system v0.1.0          [sync: ✅]  │
├──────────────┬──────────────────────────────┤
│ 📁 rules/    │ rules/design-rules.md        │
│ 📁 taste/    │                              │
│ 📁 layouts/  │ # Design Rules — Hard        │
│ 📁 textures/ │ Constraints                  │
│ 📁 effects/  │                              │
│ 📁 prompts/  │ > These are not suggestions. │
│ 📁 fonts/    │ These are laws.              │
│ 📁 refs/     │                              │
│ 📁 anti-refs/│ ## Banned Aesthetics         │
│ 📁 agents/   │                              │
│ 📁 apps/     │ ### Glassmorphism            │
│ 📁 tui/      │ - backdrop-filter: blur()    │
│              │   — banned except in         │
│              │   toxic-digital mode         │
│              │                              │
│              │ ### Bento Grids              │
│              │ - Equal-sized card grids     │
│              │   — never                    │
├──────────────┴──────────────────────────────┤
│ F1:Help  F2:Edit  F3:Effects  F5:Sync  F10:│
└─────────────────────────────────────────────┘
```

## Status

**Phase**: Planning
**Next**: Create prototype with Textual
**Dependencies**: Python 3.10+, Textual library
