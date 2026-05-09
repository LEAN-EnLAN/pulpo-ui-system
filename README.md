# pulpo-ui-system

> A visual operating system. Not a component library. Not a design system. A taste machine.

## What This Is

`pulpo-ui-system` is a **personal visual ideology** — a set of rules, references, textures, effects, and prompts that define how interfaces should look, feel, and behave when built under pulpo's taste.

It is:
- **Distro-agnostic** — works on Dusky, vanilla Arch, any Linux, any machine
- **AI-native** — designed to be loaded automatically by OpenCode / Gentle AI agents when frontend work is detected
- **Syncable** — lives on GitHub, pulls cleanly, no conflicts with local dotfiles
- **Executable** — ships with Python effect scripts, TUI plans, install scripts
- **Opinionated** — bans generic SaaS aesthetics, enforces editorial minimalism, brutal typography, textured print

It is NOT:
- A React component library
- A Tailwind plugin
- A Figma kit
- A startup UI boilerplate
- Anything with glassmorphism, bento grids, or gradient backgrounds

## Architecture

```
pulpo-ui-system/
├── rules/              # Hard constraints — what is banned, what is allowed
├── taste/              # Emotional modes and their visual DNA
├── layouts/            # Layout primitives and composition rules
├── textures/           # Texture system — halftone, scanlines, noise, ink
├── effects/            # Python CLI scripts for image processing
├── prompts/            # Injection blocks for AI agents
├── fonts/              # Font policy and pairing rules
├── references/         # Curated inspiration — what to study
├── anti-references/    # Anti-patterns — what to avoid and why
├── agents/             # Agent prompts and skill definitions
├── scripts/            # Sync, install, automation
├── apps/               # Prototype app briefs
├── tui/                # Terminal UI scope and plans
├── AGENTS.md           # Agent process instructions (read first)
└── README.md           # This file
```

## How It Works with OpenCode / Gentle AI

### Automatic Injection

When OpenCode detects frontend/UI work, it loads:

1. **Skill**: `~/.config/opencode/skills/pulpo-ui-system/SKILL.md`
   - Triggers on: frontend, UI, component, page, design, CSS, layout, responsive, animation
   - Loads: `rules/design-rules.md`, `taste/taste-system.md`, `agents/opencode-system-prompt.md`

2. **Prompt**: `~/.config/opencode/prompts/pulpo-ui-frontend-injection.md`
   - Compact injection block included in system context
   - Forces the design process before any code is written

### Manual Loading

```bash
# Install integration pointers (creates symlinks/copies in opencode config)
./scripts/pulpo-ui-install-opencode.sh

# Sync latest from GitHub
./scripts/pulpo-ui-sync.sh

# Sync and push
./scripts/pulpo-ui-sync.sh --push "updated taste modes"
```

## Emotional Modes

The system operates in six emotional modes, each with distinct visual DNA:

| Mode | Purpose | Vibe |
|------|---------|------|
| **archive-system** | Organized chaos | Library catalog, index cards, Dewey decimal |
| **sick-pink-panic** | Visceral urgency | Hot pink, high contrast, impossible to ignore |
| **brutal-type** | Typography as weapon | Oversized type, tight leading, no decoration |
| **filesystem-calm** | Structural clarity | Tree views, monospace, terminal honesty |
| **toxic-digital** | Glitch and decay | CRT, corruption, signal loss, digital rot |
| **editorial-minimal** | Restrained power | Swiss grids, white space, typographic hierarchy |

See `taste/taste-system.md` for full specifications.

## Design Philosophy

### Banned
- Glassmorphism, frosted glass, blur backgrounds
- Bento grids, card-based everything
- Startup gradients (purple→blue, pink→orange)
- Giant rounded corners (border-radius > 4px needs justification)
- Fake premium UI (shadows that don't exist in print)
- Generic SaaS dashboards
- AI-generated placeholder art
- "Modern" design system defaults

### Required
- Editorial minimalism with intentional asymmetry
- Brutal typography as primary visual element
- Textured surfaces (halftone, scanlines, ink bleed, noise)
- Filesystem and archive aesthetics
- Chaotic internet artifacts used deliberately
- Emotional composition — every screen should have a mood
- Anti-startup design — no one should mistake this for a SaaS landing page

## Sync Workflow

```
GitHub ←→ pulpo-ui-system ←→ OpenCode skill pointer
                ↓
        ./scripts/pulpo-ui-sync.sh
                ↓
        ./scripts/pulpo-ui-install-opencode.sh
```

1. Edit files in this repo
2. Commit and push to GitHub
3. Run `pulpo-ui-sync.sh` on any machine to pull updates
4. Run `pulpo-ui-install-opencode.sh` to refresh OpenCode integration

## License

Personal use. This is a taste system, not a product.
