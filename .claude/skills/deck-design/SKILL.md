---
name: deck-design
description: This deck's design system, adapted from Verba's "Tidewater" palette — colour/shape/type tokens in styles/tokens.css, the custom layouts (cover, section, default, split, statement, question) and components (FeatureCard, ChatWindow/ChatMsg, Verdict, Callout, Ripple), with the slide patterns each belongs in. Use when writing or restyling any slide, adding a layout or component, or choosing colours, icons or spacing.
---

# Deck design system

Aesthetic: Verba's "Tidewater", made modern and sans-serif for a corporate room.
Cool sea-glass paper, deep-water ink, one teal accent, bright aqua for decoration only.
Rounded surfaces with a soft cool lift, ripple rings as the one ornament.
Calm: no gradients beyond a faint corner glow, no emoji, one icon family.

The audience is **not technical** and watches **online, on a shared screen**, often in a
small window. Every design choice serves legibility at that size: large type, one idea per slide, few words, high contrast.

## Tokens: `styles/tokens.css`

Never hardcode a hex value or use a Tailwind palette colour (`text-blue-600`) in a slide,
layout or component. Use the variables.

| Token | Use |
|---|---|
| `--c-bg` | slide background |
| `--c-surface` | cards, chat window, bubbles |
| `--c-sunken` | tracks, inactive fills, inline `code` |
| `--c-rule` | hairlines, card borders |
| `--c-ink` / `--c-ink-soft` / `--c-muted` | title and body / secondary prose / captions, footer |
| `--c-accent` + `--c-accent-ink` | teal: kickers, icons, the user's chat bubble; text on it |
| `--c-accent-soft` | tinted panels: icon wells, tip callouts, corner glow |
| `--c-aqua` | **decoration only** (ripples, bullets, rules). Too light for text |
| `--c-hero` + `--c-hero-ink` | solid teal slab (cover accents) and text on it; `section` uses `--c-ink` as its dark ground |
| `--c-good(-soft)` / `--c-bad(-soft)` / `--c-warn(-soft)` | right / wrong / caution, nothing else |
| `--r-sm` 8 · `--r-md` 14 · `--r-lg` 22 · `--r-pill` | radii: chips / callouts, verdicts / cards, chat |
| `--shadow` | the one card lift |
| `--f-display` Manrope · `--f-ui` Inter · `--f-mono` | headings / everything else / rare code |

Fonts are bundled from `@fontsource-variable/*` in `styles/index.ts` so the deck renders
offline. To add a font: install the package, import it there, add a token.

Base type (`styles/base.css`): body 1.25rem, `h1` 2.4rem Manrope 700. Helper classes:
`.kicker` (small caps label), `.lead` (larger soft paragraph), `.muted`.

## Icons

**Lucide only** (`i-lucide-<name>`, from `@iconify-json/lucide`): thin line icons, the web
sibling of the Feather set Verba uses. Browse names at https://lucide.dev/icons.
Never mix in another family, never use emoji as icons.

## Layouts: `layouts/`

| Layout | Slots | Frontmatter | Pattern |
|---|---|---|---|
| `cover` | default (`#` + one-line `p`) | `kicker`, `footer` | first slide only |
| `section` | default (`#` + promise `p`) | `number: '01'` | chapter start; quote the number. "Orbit" design: dark ground, rings from the bottom-right, one aqua dot that moves to a further ring each chapter (computed from `number` and the count of section slides). Keep chapter titles short: two lines at most |
| `default` | default | `kicker` | `#` pinned top, the rest centred in the remaining height |
| `split` | default (heading), `::left::`, `::right::` | `kicker`, `ratio` | explanation beside a chat mock or image |
| `statement` | default (`#` + `p`) | `kicker` | the one takeaway of a chapter |
| `question` | default (`#`) | `kicker` | **not used**: the deck is an online lecture with no audience interaction |

`default` centres its body with `margin-top: auto` on the element after `h1` and an
empty `::after` spacer with `margin-bottom: auto`. A slide whose body is a single wrapper `<div>`
(a grid) therefore centres as one block, which is what you want.

The footer (`global-top.vue`) hides itself on `cover`, `section` and `question`. A new
full-bleed layout must be added to that list.

## Components: `components/`

### `<FeatureCard icon title>`
Icon well + title + one line. In a grid of 3 or 4: `<div class="grid grid-cols-2 gap-4">`
(4 items) or `grid-cols-3` (3 items). One line of body each; if it needs two sentences
it belongs on its own slide.

### `<ChatWindow [title] [input]>` + `<ChatMsg from="you|ai">`
A brand-free chat assistant: the core visual of the course. Put Markdown inside
`<ChatMsg>` with blank lines around it. Keep exchanges to 2–4 messages. Use it in the
right column of `split` (`ratio: 2/5`). Reveal the AI reply with `v-click` on the
`<ChatMsg from="ai">` when the room should read the prompt first.

### `<Verdict type="good|bad" [label]>`
A worked example marked "Așa da" / "Așa nu". Always as a pair inside one
`<div class="grid grid-cols-2 gap-6">` on a `default` slide, so both share a height.
Bad on the left, good on the right. Put the prompt in straight quotes; an optional
`<p class="muted text-base mt-3">` explains why.

### `<Callout type="tip|warn|rule" [title]>`
Verba's "gist" panel. `tip` teal for a practical hint, `warn` amber for a risk, `rule` red
for a hard company rule (data, confidentiality). At most one per slide. Spacing classes
(`class="mt-6"`) go directly on it.

### `<Ripple [rings] [tone="aqua|light"]>`
Concentric rings. Decoration only, used by `cover` (`section` draws its own SVG orbit). Absolutely position it
inside an `overflow: hidden` parent. Do not scatter it on content slides.

### `<WhyHow [stacked]>` with `#why` and `#how` slots
The shape of every rule slide: a neutral "De ce" panel, then a tinted "Cum" panel.
Side by side on a `default` slide; `stacked` inside a `split` column. The slide title
*is* the rule, phrased as an action.

### `<Steps :items [vertical] [cols]>`
Numbered cards. `items` is `[{ title, text? }]`. Default: one row (≤ 4 items).
`vertical`: one column (≤ 3 items, short titles). `cols="3"`: a grid filled row by row,
for 5–6 items. A vertical list of 5 with text overflows the slide.

### `<FeatureCard stacked>`
Icon above the text instead of beside it. Use it in grids of 4–5 columns.

### `<Autocomplete :steps>`
"Nu caută. Completează." as a phone keyboard: each row is the sentence one word longer,
with three suggestion chips and the picked one filled. `steps` is
`[{ text, chips: [a, b, c], pick }]`. Pick an example where the likely word is wrong.

### `<ProjectWindow name [files] [chats]>`
Brand-free mock of a chat-assistant project; the slot is the project's instructions
(Markdown, a short list works). Right column of `split`.

### `<LongChat />`
Illustration for "long chats lose the middle". No props.

### `<UseCase>` with `#problem`, `#how`, `#check` slots
A real task in three short rows (grey, accent, amber). Left column of a `split`, with the
request in a `<ChatWindow>` on the right. Titles of these slides fit on one line.

### `<PromptPart letter v-click>`
One CO-STAR piece of a prompt being built up, one click per letter. Stack them in a
bordered box so the prompt grows in place.

### Sources and notes
No sources on slides: they live in `docs/surse.md`. Every slide ends with presenter notes
(`<!-- ... -->`, Romanian, spoken register, `[click]` where a reveal happens).

### Inline marks (`styles/base.css`)
- `<span class="flag">…</span>`: a planted mistake or personal data to remove (wavy red).
- `<span class="placeholder">[Petentul]</span>`: an anonymised slot.
- Markdown tables get hairline rows and accent headers automatically.

## Adding a component or layout

1. One file in `components/` (auto-imported by PascalCase name) or `layouts/`.
2. A doc comment at the top of `<script setup>`: what it is for, its props.
3. Scoped styles using only tokens. Markdown slots need `:deep()` to style `p`, `ul`, etc.
4. Add a row here, under the right heading, with the slide pattern it belongs in.
5. Render it in the browser at 1:1 before calling it done.
