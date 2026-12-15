<script setup lang="ts">
/**
 * Numbered steps: in a row (default), a column (`vertical`), or a grid of `cols`
 * columns filled row by row.
 *   items → [{ title, text? }]
 */
defineProps<{ items: { title: string; text?: string }[]; vertical?: boolean; cols?: number }>()
</script>

<template>
  <ol :class="['steps', { vertical, grid: cols }]" :style="cols ? { gridTemplateColumns: `repeat(${cols}, 1fr)` } : undefined">
    <li v-for="(s, i) in items" :key="s.title" class="step">
      <span class="num">{{ i + 1 }}</span>
      <div>
        <div class="title">{{ s.title }}</div>
        <div v-if="s.text" class="text">{{ s.text }}</div>
      </div>
    </li>
  </ol>
</template>

<style scoped>
.steps {
  list-style: none !important;
  padding: 0 !important;
  margin: 0 !important;
  display: grid;
  grid-auto-flow: column;
  grid-auto-columns: 1fr;
  gap: 1rem;
}
.steps.vertical, .steps.grid { grid-auto-flow: row; gap: 0.75rem; }
.grid .step { align-items: center; }
.step {
  margin: 0 !important;
  display: flex;
  gap: 0.8rem;
  align-items: flex-start;
  background: var(--c-surface);
  border: 1px solid var(--c-rule);
  border-radius: var(--r-md);
  padding: 1rem 1.1rem;
}
.vertical .step { padding: 0.7rem 1rem; align-items: center; }
.num {
  flex: none;
  display: grid;
  place-items: center;
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: var(--c-accent);
  color: var(--c-accent-ink);
  font-family: var(--f-display);
  font-weight: 700;
  font-size: 0.95rem;
}
.title { font-family: var(--f-display); font-weight: 700; font-size: 1.1rem; line-height: 1.3; }
.text { color: var(--c-ink-soft); font-size: 0.95rem; line-height: 1.4; margin-top: 0.15rem; }
</style>
