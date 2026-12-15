# AI la birou: project guide

A **Slidev** deck for CRAP (Republic of Moldova), teaching public-sector employees in
non-technical roles to use chat-based generative AI correctly: what it is, how to ask,
what to check, what never to paste in. Practical, not technical. Nobody watching needs to
know what a token or a model is.

**Format: an online mini-lecture** (screen share, possibly recorded). No interaction with
the audience: no questions to the room, no polls, no exercises, no "raise your hand".
Where a live session would use an exercise, the deck shows a worked example instead.

**Country: Republic of Moldova.** Laws, portals and identifiers are Moldovan (legis.md,
Monitorul Oficial al RM, IDNP, CNPDCP). The Romanian official guide (ghid-ia.ro) is a
content source for principles and examples, never for legal references. The verified
references live in `docs/content-plan.md` §B.

- Slidev 52 + Vue 3.5, pnpm, a single deck: `slides.md`
- `theme: none` + our own `layouts/`, `components/`, `styles/` (design: `deck-design` skill)
- Visual language adapted from the Verba app's "Tidewater" palette (`~/Projects/verba/src/theme`)

## Status

Deck written: 51 slides in `slides.md`, each with presenter notes. Sources for every claim
are in `docs/surse.md` (not on slides). `docs/content-plan.md` is the earlier plan (v3);
the deck has since diverged (personalisation and real-use-case chapters, no separate
example or verification chapters). Live-demo kit: `demo/raspunsuri-la-petitii.zip`.

## Content rules

- ✅ Slide prose in **Romanian** with correct diacritics (ș ț with comma below)
- ✅ Product and technical terms that people meet in English stay in English: *chat*,
  *prompt*, *AI*, *e-mail*, product names
- ✅ One idea per slide; short sentences; no jargon. If a word needs explaining, explain it
  on the slide or drop it
- ✅ Examples come from office work the audience recognises: e-mails, summaries, client
  replies, meeting notes. Never code
- ✅ Chat examples are **brand-free** (`<ChatWindow>` default title "Asistent AI") unless
  the course decides to teach a specific approved tool
- ❌ No em or en dashes in slide prose: use a colon, a comma or a full stop
- ❌ No curly or Romanian „…" quotes in prose: straight `"` only, so example prompts look
  like what people type
- ✅ Readable on a shared screen at reduced size: ≤ 40 words of body per slide, no text
  below the base size, no slide that only works with the presenter's voice
- ❌ No questions to the audience, polls, exercises or calls to interact
- ❌ No numbering in slide titles (`# 3. Prompturi`): chapter numbers live only on
  `section` slides

## Slide conventions

```md
---
kicker: Reguli de siguranță        # optional small label above the title
---

# Ce nu pui niciodată într-un chat AI

<div class="grid grid-cols-3 gap-4">
...cards...
</div>
```

Layouts and components are documented in the `deck-design` skill. Read it before writing
slides. In short: `default` for most slides, `split` for text + chat mock, `section` per
chapter, `statement` for the takeaway. `question` exists but is **not used**: the deck
is an online lecture with no audience interaction.

## Repository layout

```
ai-intro/
├── slides.md            # the deck
├── layouts/             # cover, section, default, split, statement, question
├── components/          # FeatureCard, ChatWindow/ChatMsg, Verdict, Callout, Steps, WhyHow,
│                        # ProjectWindow, LongChat, Autocomplete, UseCase, PromptPart, Ripple
├── styles/              # tokens.css (palette, radii, fonts), base.css, index.ts
├── global-top.vue       # footer: page counter only (hidden on full-bleed layouts)
├── demo/                # live-demo kit for the petitions project (files + zip)
├── docs/                # content-plan.md, surse.md (sources, not shown on slides)
├── scripts/slidev.mjs   # runs the Slidev CLI with the Node 25 localStorage fix
└── .claude/skills/      # see below
```

## Commands

```bash
pnpm install
pnpm dev        # http://localhost:3030
pnpm build      # static site in dist/
pnpm export     # PDF (needs playwright-chromium)
```

All scripts go through `scripts/slidev.mjs`: on Node 25 the global `localStorage` breaks a
transitive Slidev dependency at import time, and the wrapper applies the workaround.

Editing `slides.md`, a layout or a component hot-reloads. A **new** root file
(`global-top.vue`, a new setup hook) needs a dev-server restart.

## Pitfalls

- **Markdown inside a component renders as raw text**: it needs a blank line before and
  after it inside the tag.
- **Something in `global-bottom.vue` is invisible**: that layer sits beneath the slide and
  every layout paints an opaque background. Use `global-top.vue`.
- **Lists show no numbers or bullets**: UnoCSS preflight strips them; `styles/base.css`
  puts them back for `.slidev-layout`. A component with its own list must keep that.
- **A colour looks off-palette**: someone used a Tailwind colour class. Use a token.

## Skills (`.claude/skills/`)

| Skill | Origin | For |
|---|---|---|
| `deck-design` | written here | tokens, layouts, components, slide patterns ⭐ |
| `slide-layouts`, `slide-components` | adapted from react-native-course | Slidev layouts/components, minus Neversink |
| `slide-reveals`, `slide-presenting`, `slide-deck-config`, `slide-theming`, `slide-diagrams` | adapted from react-native-course | clicks, presenter mode/export, config, setup hooks, Mermaid |
| `slidev` | `slidevjs/slidev` (skills.sh) | official Slidev reference |
| `impeccable` | `pbakaus/impeccable` | design critique, polish, audit |
| `ui-ux-pro-max` | `nextlevelbuilder/ui-ux-pro-max-skill` | palettes, font pairings, UX rules |
| `frontend-design` | `anthropics/skills` | distinctive visual direction |

The downloaded ones are pinned in `skills-lock.json`; `npx skills update -p` refreshes them.

## Open questions

- Approved AI tools at CRAP (generic mock, or teach a specific product)?
