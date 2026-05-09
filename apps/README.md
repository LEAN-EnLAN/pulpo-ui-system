# Apps — Prototype Briefs

> Planned applications that demonstrate pulpo-ui-system in action. Each app is a proof of concept for the taste system.

## 1. filesystem-notes

**Purpose**: A note-taking app that looks like a filesystem.

**Mode**: filesystem-calm

**Concept**:
- Notes are files in a directory tree
- Folders are categories/tags
- Navigation is path-based: `/notes/projects/pulpo-ui/`
- Editor is terminal-style with monospace font
- Search is `grep`-style, full-text
- Metadata: created, modified, size, tags

**Key Features**:
- Tree view navigation (left panel)
- File content editor (center)
- Metadata/status bar (bottom)
- Command palette (Ctrl+P) for quick navigation

**Tech**: TUI (Textual/Bubbletea) or web with terminal aesthetic

---

## 2. archive-dashboard

**Purpose**: A data browsing dashboard that feels like a library catalog.

**Mode**: archive-system

**Concept**:
- Data items are index cards
- Each card shows: ID, title, category, date, tags
- Search is prominent, always visible
- Filtering feels like pulling from a card catalog drawer
- Results show classification metadata

**Key Features**:
- Card-based layout (NOT bento — index cards)
- Dense metadata on each card
- Tabbed navigation (file folder tabs)
- Search with classification filters
- Export as printable index cards

**Tech**: Web app with halftone/paper texture overlays

---

## 3. brutal-portfolio

**Purpose**: A personal portfolio that hits hard.

**Mode**: brutal-type (primary) + editorial-minimal (project pages)

**Concept**:
- Landing page: massive type, one statement
- Project pages: editorial spreads with case studies
- No "about me" fluff — work speaks
- Navigation is minimal, almost hidden
- Contact is direct, not a form

**Key Features**:
- Oversized headline as hero
- Project list as dense text, not cards
- Project pages with editorial layout
- Ink bleed texture on headlines
- No animations, no scroll effects

**Tech**: Static site (Astro/11ty) with custom CSS

---

## 4. identity-card-generator

**Purpose**: Generate identity cards / badges with pulpo-ui-system aesthetics.

**Mode**: sick-pink-panic or archive-system (user choice)

**Concept**:
- Input: name, role, organization, photo
- Output: printable identity card
- sick-pink-panic mode: hot pink, halftone, posterized photo
- archive-system mode: index card style, stamped, aged paper
- Export as PDF for printing

**Key Features**:
- Mode selector (sick-pink-panic / archive-system)
- Photo upload with automatic effect processing
- Real-time preview
- PDF export with print marks
- Batch generation for teams

**Tech**: Web app with Python backend for image processing

---

## 5. terminal-journal

**Purpose**: A daily journal that looks and feels like a terminal.

**Mode**: filesystem-calm

**Concept**:
- Each day is a file: `2024-01-15.md`
- Entries are appended like log output
- Timestamps on every entry
- Tags are like file extensions
- Search is grep through all entries

**Key Features**:
- Terminal-style input at bottom
- Entries scroll up like terminal output
- Color-coded entries by tag
- `cat`, `grep`, `ls` style commands
- Export as plain text or markdown

**Tech**: TUI (Textual/Bubbletea) — terminal native

---

## Implementation Priority

1. **terminal-journal** — simplest, purest expression of filesystem-calm
2. **brutal-portfolio** — highest visibility, best showcase
3. **filesystem-notes** — practical tool, builds on terminal-journal
4. **archive-dashboard** — demonstrates archive-system mode
5. **identity-card-generator** — combines effects + taste modes
