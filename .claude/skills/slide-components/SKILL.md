---
name: slide-components
description: Use components inside slides: this deck's own components (FeatureCard, ChatWindow/ChatMsg, Verdict, Callout, Ripple), Slidev built-ins (Toc, Link, Arrow, AutoFitText, SlidevVideo, Youtube, Transform, RenderWhen, VDrag), Iconify icons, v-mark, global layers, and writing your own component. Use when adding a callout, chat mock, icon, video, arrow, or any Vue component to a slide.
---

# Components in slides

Vue components work directly in slide Markdown, with no import. Anything in
`components/` at the project root is auto-registered, as are the theme's and any addon's.

⚠️ Markdown inside an HTML or component tag needs a **blank line before and after it**,
otherwise it is not parsed:

```md
<div class="something">

Make this **bold**.

</div>
```

## This deck's components ⭐

`components/` holds the deck's own set, documented with props and examples in the
`deck-design` skill: `<FeatureCard>`, `<ChatWindow>` + `<ChatMsg>`, `<Verdict>`,
`<Callout>`, `<Ripple>`. Use them before reaching for raw HTML. Neversink is **not**
installed: `<Admonition>`, `<StickyNote>`, `<SpeechBubble>`, ## Icons

Any Iconify set is a tag once its package is installed:

```md
<mdi-account-circle />
<carbon-badge class="text-3xl text-red-400" />
<logos-vue />
```

Install `@iconify-json/{collection}` — `mdi`, `carbon`, `logos`, `twemoji`, `uim`, `tabler`,
and so on. Browse at icones.js.org. Icons style like any element.

⚠️ **Icon resolution can hijack your own component.** unplugin-icons claims any unknown
PascalCase tag whose kebab-case form starts with a collection prefix — `<LessonGrid />`
becomes the icon `la/b-grid` and the build fails with "Icon not found". Registering the
component globally in `setup/main.ts` is *not* enough, because auto-import directories are
resolved before resolvers. The fix is to add the component's directory to
`slidev.components.dirs` in `vite.config.ts` — not to rename the component.

## Free positioning

Add `v-drag` to place a component anywhere by dragging; give it a fixed `width` /
`maxWidth` first.

```vue
<Admonition title="Aside" color="teal-light" width="300px" v-drag />
```

Double-click to start dragging, arrow keys to nudge, `Shift` to keep the aspect ratio,
click outside to stop. The position is written back into the slide's `dragPos` frontmatter —
don't hand-edit it.

`<v-drag pos="name">…</v-drag>` wraps arbitrary content. Height `_` (component) or `NaN`
(directive) means "fit the content".

## Utility classes

`==highlighted text==` renders a highlight in Markdown. Everything else is UnoCSS/Tailwind
utilities, usable directly in slide HTML (`grid grid-cols-3 gap-4`, `mt-6`, `text-base`).
Colours come from the CSS variables in `styles/tokens.css`, never from Tailwind palette
names, so the deck stays on one palette.

## Persistent elements

Components that should appear on every slide go in a global layer at the project root:
`global-top.vue`, `global-bottom.vue` (one instance each), `slide-top.vue`,
`slide-bottom.vue` (one per slide), `custom-nav-controls.vue`.

⚠️ `global-bottom.vue` renders *beneath* the slide. Every layout here paints an opaque
background, so anything in it is invisible. This deck's footer lives in `global-top.vue`.

Use `$nav` to make them
conditional:

```vue
<template>
  <footer v-if="$nav.currentLayout !== 'cover'" class="absolute bottom-0 right-0 p-2">
    {{ $nav.currentPage }} / {{ $nav.total }}
  </footer>
</template>
```

Prefer the per-slide layers when exporting, or pass `--per-slide`, so each page gets the
right state.

## Marking and highlighting

`v-mark` draws a hand-drawn Rough Notation over an element:

```md
<span v-mark.underline.orange>underlined in orange</span>
<span v-mark.circle.red>circled</span>
<span v-mark="{ at: 5, color: '#234', type: 'box' }">explicit options</span>
```

Types: `underline` (default), `box`, `circle`, `highlight`, `strike-through`, `crossed-off`.
Colors are UnoCSS color names as modifiers, or `color:` in the object form. It behaves like
`v-click` — it triggers on a click and takes the same value format (`v-mark="'+1'"`), so
it can annotate something already on screen at the moment you talk about it.

## Writing your own

A `.vue` file in `components/` is auto-imported by its PascalCase filename. It has access
to the global context (`$slidev`, `$nav`, `$clicks`, `$page`, `$renderContext`), so a
component can react to clicks:

```vue
<script setup>
const props = defineProps({ label: String })
</script>

<template>
  <div v-if="$clicks > 2">{{ label }}</div>
</template>
```

## Related skills

`slide-layouts` for the layout each component sits in, `slide-theming` for writing your own
component and the slide lifecycle hooks (`onSlideEnter` rather than `onMounted`).
