<script setup lang="ts">
/**
 * The shape of a rule slide: why the rule exists, then what to do.
 * Slots: #why and #how. `stacked` puts them one above the other (for split layouts).
 */
defineProps<{ stacked?: boolean }>()
</script>

<template>
  <div :class="['wh', { stacked }]">
    <div class="panel why">
      <div class="label"><span class="i-lucide-circle-help" /> De ce</div>
      <div class="body"><slot name="why" /></div>
    </div>
    <div class="panel how">
      <div class="label"><span class="i-lucide-circle-check" /> Cum</div>
      <div class="body"><slot name="how" /></div>
    </div>
  </div>
</template>

<style scoped>
.wh { display: grid; grid-template-columns: 1fr 1fr; gap: 1.25rem; }
.wh.stacked { grid-template-columns: 1fr; gap: 0.9rem; }
.panel { border-radius: var(--r-md); padding: 1.1rem 1.3rem 1.2rem; }
.why { background: var(--c-surface); border: 1px solid var(--c-rule); }
.how { background: var(--c-accent-soft); border: 1px solid color-mix(in srgb, var(--c-accent) 25%, transparent); }
.label {
  display: flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  margin-bottom: 0.5rem;
}
.why .label { color: var(--c-muted); }
.how .label { color: var(--c-accent); }
.body { font-size: 1.1rem; line-height: 1.5; color: var(--c-ink); }
.body :deep(p) { margin: 0 0 0.4rem; }
.body :deep(p:last-child), .body :deep(ul:last-child) { margin-bottom: 0; }
.body :deep(li) { margin: 0.2rem 0; }
</style>
