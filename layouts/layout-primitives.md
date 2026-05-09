# Layout Primitives

> Building blocks for composition. Pick one, adapt it, break it intentionally.

## Primitive 1: The Asymmetric Split

```
┌─────────────────────────────────────────────┐
│                                             │
│  ┌─────────────────────┐  ┌──────────────┐ │
│  │                     │  │              │ │
│  │   Dominant area     │  │  Secondary   │ │
│  │   (60-70% width)    │  │  (30-40%)    │ │
│  │                     │  │              │ │
│  │                     │  │              │ │
│  └─────────────────────┘  └──────────────┘ │
│                                             │
└─────────────────────────────────────────────┘
```

**Use when**: One element should dominate, another supports.
**Ratios**: 5/7, 3/8, 2/5 — never 50/50.
**Break it**: Offset the divider. Make it diagonal. Let dominant overflow.

## Primitive 2: The Dense Grid

```
┌─────────────────────────────────────────────┐
│ ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐ │
│ │    │ │    │ │    │ │    │ │    │ │    │ │
│ └────┘ └────┘ └────┘ └────┘ └────┘ └────┘ │
│ ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐ │
│ │    │ │    │ │    │ │    │ │    │ │    │ │
│ └────┘ └────┘ └────┘ └────┘ └────┘ └────┘ │
└─────────────────────────────────────────────┘
```

**Use when**: Data density is the feature (archive-system, filesystem-calm).
**NOT bento**: Cells are NOT equal importance. Some are headers, some are data, some are metadata.
**Break it**: Merge cells. Skip cells. Let one cell span multiple rows.

## Primitive 3: The Terminal Column

```
┌─────────────────────────────────────────────┐
│ $ ls -la                                    │
│                                             │
│ drwxr-xr-x  12 pulpo  staff   384 Jan  5 09 │
│ -rw-r--r--   1 pulpo  staff  2048 Jan  5 09 │
│ -rwxr-xr-x   1 pulpo  staff   512 Jan  5 09 │
│ drwxr-xr-x   3 pulpo  staff    96 Jan  5 09 │
│ -rw-r--r--   1 pulpo  staff  4096 Jan  5 09 │
│                                             │
│ 15 files, 8 directories                      │
└─────────────────────────────────────────────┘
```

**Use when**: Structural clarity is the goal (filesystem-calm).
**Rules**: Monospace, left-aligned, metadata-rich, no decoration.
**Break it**: Add color as semantic signal. Highlight the active row.

## Primitive 4: The Editorial Spread

```
┌─────────────────────────────────────────────┐
│                                             │
│  HEADLINE                                   │
│  that spans                                 │
│  multiple lines                             │
│                                             │
│  ┌───────────────┐                          │
│  │               │  Body text column        │
│  │   Image       │  with comfortable        │
│  │               │  reading width.          │
│  │               │  Serif font.             │
│  └───────────────┘  Good leading.           │
│                                             │
│  Caption: image description                 │
│                                             │
└─────────────────────────────────────────────┘
```

**Use when**: Reading is the primary activity (editorial-minimal).
**Rules**: Large margins, type hierarchy, image with caption.
**Break it**: Let headline overflow. Place image full-bleed. Overlap text on image.

## Primitive 5: The Poster Stack

```
┌─────────────────────────────────────────────┐
│                                             │
│                                             │
│         DOMINANT                            │
│         TYPE                                │
│         ELEMENT                             │
│                                             │
│                                             │
│  ─────────────────────                      │
│  Supporting text, small                     │
│                                             │
│  Metadata · Date · ID                       │
│                                             │
└─────────────────────────────────────────────┘
```

**Use when**: Impact is the goal (brutal-type, sick-pink-panic).
**Rules**: One massive element, everything else small. Extreme contrast.
**Break it**: Rotate the headline. Overlap elements. Let type bleed off edges.

## Primitive 6: The Index Card

```
┌──────────────────────┐
│ ID: 2024-0042        │
│ ───────────────────  │
│                      │
│ Title of the item    │
│ goes here in a       │
│ readable font.       │
│                      │
│ ───────────────────  │
│ Category: Design     │
│ Date: 2024-01-15     │
│ Tags: ui, taste      │
└──────────────────────┘
```

**Use when**: Browsing and cataloging (archive-system).
**Rules**: Metadata everywhere, clear ID, category, date.
**Break it**: Vary card sizes. Let some cards show preview. Stack cards with offset.

## Composition Rules

1. **Pick ONE primitive as the base.** Don't mix primitives randomly.
2. **Break it intentionally.** Establish the pattern, then violate it with purpose.
3. **Asymmetry is default.** If your layout is perfectly symmetric, you're doing it wrong.
4. **Density varies.** Some areas dense, some sparse. Don't normalize.
5. **Structure is invisible.** If the user notices the grid, you failed.
