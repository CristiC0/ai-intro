<script setup lang="ts">
/**
 * A real task, told in three short rows: the problem, how to do it with AI
 * correctly, and what you still check. Slots: #problem, #how, #check.
 * Left column of a `split`; the right column shows the request in a <ChatWindow>.
 */
</script>

<template>
  <div class="uc">
    <div class="row">
      <div class="label"><span class="i-lucide-clock-alert" /> Problema</div>
      <div class="body"><slot name="problem" /></div>
    </div>
    <div class="row how">
      <div class="label"><span class="i-lucide-sparkles" /> Cu AI, corect</div>
      <div class="body"><slot name="how" /></div>
    </div>
    <div class="row check">
      <div class="label"><span class="i-lucide-search-check" /> Verifici</div>
      <div class="body"><slot name="check" /></div>
    </div>
  </div>
</template>

<style scoped>
.uc { display: flex; flex-direction: column; gap: 0.7rem; }
.row { border-left: 3px solid var(--c-rule); padding: 0.15rem 0 0.15rem 0.9rem; }
.how { border-color: var(--c-accent); }
.check { border-color: var(--c-warn); }
.label {
  display: flex;
  align-items: center;
  gap: 0.35rem;
  font-size: 0.7rem;
  font-weight: 700;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--c-muted);
  margin-bottom: 0.15rem;
}
.how .label { color: var(--c-accent); }
.check .label { color: var(--c-warn); }
.body { font-size: 1.05rem; line-height: 1.45; }
.body :deep(p) { margin: 0; }
</style>
