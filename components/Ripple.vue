<script setup lang="ts">
/**
 * Concentric rings: Verba's water-ripple ornament. Decoration only.
 * Position it absolutely inside an `overflow: hidden` parent.
 */
withDefaults(defineProps<{ rings?: number; tone?: 'aqua' | 'light' }>(), { rings: 6, tone: 'aqua' })
</script>

<template>
  <svg viewBox="0 0 200 200" aria-hidden="true" :class="['ripple', tone]">
    <circle
      v-for="i in rings"
      :key="i"
      cx="100"
      cy="100"
      :r="(100 / rings) * i - 0.6"
      fill="none"
      :stroke-width="i === 1 ? 1.4 : 0.6"
      :opacity="1 - (i - 1) / (rings + 1)"
    />
    <circle cx="100" cy="100" :r="100 / rings / 3" class="core" />
  </svg>
</template>

<style scoped>
.ripple.aqua circle { stroke: var(--c-aqua); }
.ripple.light circle { stroke: var(--c-hero-ink); }
.ripple .core { stroke: none; fill: var(--c-aqua); }
</style>
