<script setup lang="ts">
/**
 * Chapter divider, "Orbit": deep-water background, thin concentric rings rising from
 * the bottom-right corner, and one bright dot that sits on a different ring for each
 * chapter, so the dot travels outward as the course advances.
 * `number` is the chapter's position ("01"); the slide's `#` is the chapter name,
 * an optional paragraph its promise.
 */
import { computed } from 'vue'
import { useNav } from '@slidev/client'

const props = defineProps<{ number?: string }>()

const W = 980
const H = 552
const CX = 840
const CY = 620
const R0 = 90
const STEP = 55
const rings = Array.from({ length: 14 }, (_, i) => R0 + i * STEP)

const { slides } = useNav()
const total = computed(() =>
  Math.max(1, slides.value.filter(s => s.meta?.slide?.frontmatter?.layout === 'section').length),
)
const index = computed(() => Math.max(0, Number.parseInt(props.number ?? '1', 10) - 1))

// Chapter n sits on ring n (counting from the centre); the angle tilts left as chapters
// advance, but stays in the right half so the dot never touches the title.
const ring = computed(() => Math.min(rings.length - 1, index.value + 1))
const dot = computed(() => {
  const t = total.value > 1 ? index.value / (total.value - 1) : 0
  const a = ((262 - t * 26) * Math.PI) / 180
  const r = rings[ring.value]
  return { x: CX + r * Math.cos(a), y: CY + r * Math.sin(a) }
})
</script>

<template>
  <div class="slidev-layout layout-section">
    <svg class="art" :viewBox="`0 0 ${W} ${H}`" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
      <circle
        v-for="(r, i) in rings"
        :key="r"
        :cx="CX"
        :cy="CY"
        :r="r"
        fill="none"
        :class="['ring', { on: i === ring }]"
      />
      <circle :cx="dot.x" :cy="dot.y" r="26" class="halo" />
      <circle :cx="dot.x" :cy="dot.y" r="11" class="dot" />
    </svg>
    <div class="veil" />
    <div class="content">
      <div v-if="number" class="number">{{ number }}</div>
      <slot />
    </div>
  </div>
</template>

<style scoped>
.layout-section {
  position: relative;
  overflow: hidden;
  background: var(--c-ink);
  padding: 3.5rem 4.2rem;
  display: flex;
  align-items: center;
}
.art { position: absolute; inset: 0; width: 100%; height: 100%; }
/* Fades the rings out behind the text, so a bright ring never crosses the title. */
.veil { position: absolute; inset: 0; background: linear-gradient(90deg, var(--c-ink) 0%, rgb(13 38 51 / 0.92) 38%, rgb(13 38 51 / 0) 62%); }
.ring { stroke: var(--c-aqua); stroke-width: 1.4; opacity: 0.22; }
.ring.on { stroke-width: 2.2; opacity: 0.8; }
.halo { fill: var(--c-aqua); opacity: 0.18; }
.dot { fill: var(--c-aqua); }

.content { position: relative; width: 52%; }
.number {
  display: flex;
  align-items: center;
  gap: 0.8rem;
  font-family: var(--f-display);
  font-size: 1rem;
  font-weight: 800;
  letter-spacing: 0.25em;
  color: var(--c-aqua);
  margin-bottom: 1.2rem;
}
.number::after { content: ''; width: 3rem; height: 2px; background: currentColor; opacity: 0.6; }
.content :deep(h1) { color: var(--c-hero-ink); font-size: 3.2rem; line-height: 1.04; letter-spacing: -0.02em; }
.content :deep(p) { color: rgb(243 251 252 / 0.78); font-size: 1.25rem; margin-top: 0.8rem; }
</style>
