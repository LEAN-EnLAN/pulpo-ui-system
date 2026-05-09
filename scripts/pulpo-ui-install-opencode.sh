#!/usr/bin/env bash
# pulpo-ui-install-opencode.sh — Install OpenCode integration pointers
#
# Creates:
#   ~/.config/opencode/skills/pulpo-ui-system/SKILL.md  → symlink to repo skill
#   ~/.config/opencode/prompts/pulpo-ui-frontend-injection.md → symlink to repo prompt
#
# Does NOT modify opencode.json — manual step required after running this script.

set -euo pipefail

REPO_DIR="${HOME}/pulpo-ui-system"
SKILL_DIR="${HOME}/.config/opencode/skills/pulpo-ui-system"
PROMPTS_DIR="${HOME}/.config/opencode/prompts"
SKILL_TARGET="${SKILL_DIR}/SKILL.md"
PROMPT_TARGET="${PROMPTS_DIR}/pulpo-ui-frontend-injection.md"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

info()  { echo -e "${GREEN}[pulpo-ui-install]${NC} $*"; }
warn()  { echo -e "${YELLOW}[pulpo-ui-install]${NC} $*"; }
error() { echo -e "${RED}[pulpo-ui-install]${NC} $*"; }

# Check repo exists
if [ ! -d "${REPO_DIR}" ]; then
    error "Repository not found: ${REPO_DIR}"
    exit 1
fi

# Ensure target directories exist
mkdir -p "${SKILL_DIR}"
mkdir -p "${PROMPTS_DIR}"

# Install skill pointer
info "Installing skill pointer..."
if [ -L "${SKILL_TARGET}" ] || [ -f "${SKILL_TARGET}" ]; then
    warn "Existing skill file found. Updating..."
    rm -f "${SKILL_TARGET}"
fi

# Create SKILL.md that references the repo
cat > "${SKILL_TARGET}" << 'SKILLEOF'
# pulpo-ui-system — OpenCode Skill

## Trigger

Load this skill when ANY of these conditions are detected:
- User asks to build, modify, or review UI components, pages, or layouts
- User mentions: frontend, UI, component, page, design, CSS, layout, responsive, animation, visual, style, theme
- File context includes: `.css`, `.scss`, `.tsx`, `.jsx`, `.vue`, `.svelte`, `.html`, `.astro`
- User sends screenshots or design assets for review
- User asks to verify design quality, check accessibility, or review UI

## What to Load

When triggered, read these files from `~/pulpo-ui-system/`:

1. `AGENTS.md` — The 6-step process (MANDATORY)
2. `rules/design-rules.md` — Hard constraints (banned aesthetics, anti-slop)
3. `taste/taste-system.md` — Emotional modes (pick one before designing)
4. `agents/opencode-system-prompt.md` — Full agent training prompt
5. `layouts/layout-primitives.md` — Layout building blocks
6. `textures/texture-system.md` — Texture layers
7. `fonts/font-policy.md` — Font choices and pairings

## Process

The agent MUST follow this sequence:
1. Analyze references → 2. Structure → 3. Typography → 4. Texture → 5. Effects → 6. Refinement

Skipping any step is a violation. Jumping straight to code is a violation.

## Quick Anti-Slop Check

Before delivering:
- No glassmorphism, bento grids, startup gradients, giant rounded corners
- No generic SaaS patterns (hero sections, feature grids, testimonial carousels)
- No debug artifacts, TODOs, placeholder content
- Every element must be justified

## Repo Location

`~/pulpo-ui-system/`

## Sync

To update this skill after repo changes:
```bash
~/pulpo-ui-system/scripts/pulpo-ui-sync.sh
~/pulpo-ui-system/scripts/pulpo-ui-install-opencode.sh
```
SKILLEOF

info "Skill pointer installed: ${SKILL_TARGET}"

# Install prompt pointer
info "Installing prompt pointer..."
if [ -L "${PROMPT_TARGET}" ] || [ -f "${PROMPT_TARGET}" ]; then
    warn "Existing prompt file found. Updating..."
    rm -f "${PROMPT_TARGET}"
fi

# Create the frontend injection prompt
cat > "${PROMPT_TARGET}" << 'PROMPTEOF'
# pulpo-ui-system — Frontend Injection Prompt

You are operating under pulpo-ui-system visual rules. Before writing any UI code:

1. Read ~/pulpo-ui-system/AGENTS.md — follow the 6-step process
2. Read ~/pulpo-ui-system/rules/design-rules.md — hard constraints
3. Read ~/pulpo-ui-system/taste/taste-system.md — pick an emotional mode
4. Declare: MODE + EMOTIONAL PURPOSE before any code
5. Process: references → structure → typography → texture → effects → refinement
6. Never jump straight to implementation

Banned: glassmorphism, bento grids, startup gradients, border-radius > 4px, fake shadows, hero sections, feature grids, testimonial carousels, confetti animations, lorem ipsum, generic SaaS patterns.

Required: editorial minimalism, brutal typography, textured surfaces, intentional asymmetry, emotional composition, anti-startup design.

Full rules: ~/pulpo-ui-system/rules/design-rules.md
Full taste system: ~/pulpo-ui-system/taste/taste-system.md
Agent training: ~/pulpo-ui-system/agents/opencode-system-prompt.md
PROMPTEOF

info "Prompt pointer installed: ${PROMPT_TARGET}"

# Next steps
echo ""
info "============================================"
info "Integration pointers installed successfully."
info "============================================"
echo ""
warn "NEXT STEP REQUIRED: Add to opencode.json"
echo ""
echo "Edit ~/.config/opencode/opencode.json and add:"
echo ""
echo '  "skills": ['
echo '    ...existing skills,'
echo '    "pulpo-ui-system"'
echo '  ]'
echo ""
echo "And optionally add to prompts array:"
echo ""
echo '  "prompts": ['
echo '    ...existing prompts,'
echo '    {"name": "pulpo-ui-frontend", "file": "prompts/pulpo-ui-frontend-injection.md"}'
echo '  ]'
echo ""
info "After editing opencode.json, restart OpenCode to load the skill."
echo ""
