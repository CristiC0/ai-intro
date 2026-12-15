---
name: slide-layouts
description: Choose and configure a slide layout: this deck's own layouts (default, cover, section, split, statement, question) and the Slidev built-ins (center, two-cols, image-left, iframe, fact…), their slots and the ::slot:: sugar. Use when picking a layout, splitting a slide into columns, or a slot renders as raw text.
---

# Slide layouts

A layout is chosen per slide with `layout:` in that slide's frontmatter. Layouts expose
named slots, filled with the `::name::` sugar:

```md
---
layout: two-cols
---

Content of the default slot

::right::

Content of the right slot
```

⚠️ **Always leave a blank line after a `::name::` marker.** Markdown directly on the next
line is not parsed — this is the single most common cause of a slide rendering as raw text.

## This deck's own layouts ⭐

The deck runs on `theme: none`. These files in `layouts/` are what you normally use; they
override the built-ins of the same name. Full props and examples: the `deck-design` skill.

| Layout | Use for | Frontmatter |
|---|---|---|
| `default` (implicit) | most content slides: `#` title at the top, body centred below | `kicker` |
| `cover` | the first slide | `kicker`, `footer` |
| `section` | chapter divider on the teal slab | `number` (`'01'`) |
| `split` | title on top, two columns (`::left::`, `::right::`) | `kicker`, `ratio` (`1/2`, `2/5`, `3/5`) |
| `statement` | one sentence the room must remember | `kicker` |
| `question` | a question put to the room, in a speech bubble | `kicker` |

## Slidev built-in layouts

Still available, but unstyled under `theme: none` unless a file in `layouts/` overrides
them. Prefer the layouts above; add a new one to `layouts/` rather than styling a built-in
per slide.

| Layout | Purpose | Frontmatter |
|---|---|---|
| `default` | plain content | — |
| `center` | content centered on screen | — |
| `cover` | title page (auto-applied to slide 1) | — |
| `intro` | title, description, author | — |
| `section` | start of a new section | — |
| `statement` | a single affirmation | — |
| `fact` | one fact or number, prominent | — |
| `quote` | a quotation | — |
| `full` | uses the whole screen | — |
| `end` | final slide | — |
| `none` | no styling at all | — |
| `two-cols` | side by side, `::right::` slot | — |
| `two-cols-header` | full-width header, then two columns; `::left::`, `::right::` | — |
| `image` | image as the content | `image:` |
| `image-left` / `image-right` | image one side, content the other | `image:`, `class:` |
| `iframe` | a web page as the content | `url:` |
| `iframe-left` / `iframe-right` | web page one side, content the other | `url:`, `class:` |

## Slot mechanics

`::name::` is sugar for `<template v-slot:name>`. You can name `::default::` explicitly and
put slots in any order:

```md
---
layout: two-cols
---

::right::

# Right (written first)

::default::

# Left
```

## Writing your own layout

Drop a `.vue` file in `layouts/` at the project root; the filename becomes the layout name.
Slidev picks it up automatically, and a local layout overrides a theme layout of the same
name.

## Related skills

`slide-components` for what goes inside a layout, `slide-theming` for writing your own layout, slide-scoped styles, and `zoom` / `Transform` sizing.
