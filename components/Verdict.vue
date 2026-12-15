<script setup lang="ts">
/**
 * A worked example marked good or bad: a weak prompt next to a better one,
 * a safe habit next to a risky one. Body is the slot; `label` overrides the default tag.
 * Pair them inside one `grid grid-cols-2` so both cards share a height.
 */
const props = defineProps<{ type: 'good' | 'bad'; label?: string }>()
const tag = props.label ?? (props.type === 'good' ? 'Așa da' : 'Așa nu')
</script>

<template>
  <div :class="['verdict', type]">
    <div class="tag">
      <span :class="type === 'good' ? 'i-lucide-check' : 'i-lucide-x'" />
      {{ tag }}
    </div>
    <div class="body"><slot /></div>
  </div>
</template>

<style scoped>
.verdict {
  border-radius: var(--r-md);
  border: 1px solid;
  padding: 1.3rem 1.5rem 1.4rem;
  height: 100%;
}
.good { background: var(--c-good-soft); border-color: color-mix(in srgb, var(--c-good) 35%, transparent); }
.bad { background: var(--c-bad-soft); border-color: color-mix(in srgb, var(--c-bad) 35%, transparent); }
.tag {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  margin-bottom: 0.6rem;
}
.good .tag { color: var(--c-good); }
.bad .tag { color: var(--c-bad); }
.body { font-size: 1.2rem; line-height: 1.5; }
.body :deep(p:last-child) { margin-bottom: 0; }
</style>
