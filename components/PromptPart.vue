<script setup lang="ts">
/**
 * One CO-STAR piece inside a prompt being built up: a letter badge, then the text.
 * Put `v-click` on it so the prompt grows one letter per click.
 */
defineProps<{ letter: string }>()
</script>

<template>
  <span class="pp"><span class="badge">{{ letter }}</span><slot /></span>
</template>

<style scoped>
.pp { background: var(--c-accent-soft); border-radius: 6px; padding: 0.1rem 0.35rem 0.1rem 0.15rem; box-decoration-break: clone; -webkit-box-decoration-break: clone; line-height: 1.9; }
.badge {
  display: inline-grid;
  place-items: center;
  width: 1.3rem;
  height: 1.3rem;
  margin-right: 0.35rem;
  border-radius: 50%;
  background: var(--c-accent);
  color: var(--c-accent-ink);
  font-family: var(--f-display);
  font-weight: 700;
  font-size: 0.75rem;
  vertical-align: 0.05rem;
}
</style>
