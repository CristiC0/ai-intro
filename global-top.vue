<script setup lang="ts">
/**
 * Quiet footer on content slides: just the page counter, bottom right.
 * global-TOP, not global-bottom: the bottom layer sits beneath the slide, and every
 * layout paints an opaque background that would hide it.
 */
import { computed } from 'vue'
import { useNav } from '@slidev/client'

const { currentPage, total, currentLayout } = useNav()
const hidden = computed(() => ['cover', 'section', 'question'].includes(currentLayout.value ?? ''))
</script>

<template>
  <footer v-if="!hidden" class="deck-footer">
    <span class="page">{{ currentPage }} / {{ total }}</span>
  </footer>
</template>

<style scoped>
.deck-footer {
  position: absolute;
  left: 3.5rem;
  right: 3.5rem;
  bottom: 1.1rem;
  display: flex;
  justify-content: flex-end;
  font-family: var(--f-ui);
  font-size: 0.7rem;
  color: var(--c-muted);
  letter-spacing: 0.04em;
}
.page { font-variant-numeric: tabular-nums; }
</style>
