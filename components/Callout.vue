<script setup lang="ts">
/**
 * Emphasised aside: Verba's "gist" panel (tinted fill, 3px left border).
 *   tip  → teal, a practical hint
 *   warn → amber, a risk to keep in mind
 *   rule → red, a hard company rule (data, confidentiality)
 */
const props = withDefaults(defineProps<{ type?: 'tip' | 'warn' | 'rule'; title?: string }>(), { type: 'tip' })
const icon = { tip: 'i-lucide-lightbulb', warn: 'i-lucide-triangle-alert', rule: 'i-lucide-shield-alert' }[props.type]
</script>

<template>
  <div :class="['callout', type]">
    <span :class="['icon', icon]" />
    <div>
      <div v-if="title" class="title">{{ title }}</div>
      <div class="body"><slot /></div>
    </div>
  </div>
</template>

<style scoped>
.callout {
  display: flex;
  gap: 0.8rem;
  align-items: flex-start;
  padding: 0.9rem 1.1rem;
  border-radius: var(--r-md);
  border-left: 3px solid;
}
.tip { background: var(--c-accent-soft); border-color: var(--c-accent); --tone: var(--c-accent); }
.warn { background: var(--c-warn-soft); border-color: var(--c-warn); --tone: var(--c-warn); }
.rule { background: var(--c-bad-soft); border-color: var(--c-bad); --tone: var(--c-bad); }
.icon { color: var(--tone); font-size: 1.25rem; flex: none; margin-top: 0.15rem; }
.title { font-weight: 650; color: var(--c-ink); margin-bottom: 0.15rem; }
.body { color: var(--c-ink-soft); font-size: 1.1rem; }
.body :deep(p:last-child) { margin-bottom: 0; }
</style>
