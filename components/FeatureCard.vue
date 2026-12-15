<script setup lang="ts">
/** Icon + title + one line. Use 3 or 4 in a grid: `<div class="grid grid-cols-2 gap-4">`. */
defineProps<{ icon: string; title: string; stacked?: boolean }>()
</script>

<template>
  <div :class="['card', { stacked }]">
    <span class="icon-wrap"><span :class="icon" /></span>
    <div>
      <div class="title">{{ title }}</div>
      <div class="body"><slot /></div>
    </div>
  </div>
</template>

<style scoped>
.card {
  display: flex;
  gap: 0.9rem;
  align-items: flex-start;
  background: var(--c-surface);
  border: 1px solid var(--c-rule);
  border-radius: var(--r-lg);
  box-shadow: var(--shadow);
  padding: 1.3rem 1.4rem;
}
.card.stacked { flex-direction: column; gap: 0.7rem; padding: 1.1rem; }
.icon-wrap {
  flex: none;
  display: grid;
  place-items: center;
  width: 42px;
  height: 42px;
  border-radius: var(--r-md);
  background: var(--c-accent-soft);
  color: var(--c-accent);
  font-size: 1.25rem;
}
.title { font-family: var(--f-display); font-weight: 700; font-size: 1.25rem; margin-bottom: 0.15rem; }
.body { color: var(--c-ink-soft); font-size: 1.05rem; line-height: 1.45; }
.body :deep(p) { margin: 0; }
</style>
