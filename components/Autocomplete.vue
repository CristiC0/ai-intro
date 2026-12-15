<script setup lang="ts">
/**
 * "It doesn't look things up, it continues": the phone-keyboard analogy.
 * Each row is the same sentence one word longer, with the keyboard's three
 * suggestions under it and the chosen one highlighted.
 *   steps → [{ text, chips: [a, b, c], pick: index }]
 */
defineProps<{ steps: { text: string; chips: string[]; pick: number }[] }>()
</script>

<template>
  <div class="ac">
    <div v-for="(s, i) in steps" :key="i" class="row">
      <div class="field">
        {{ s.text }} <span class="next">{{ s.chips[s.pick] }}</span><span class="caret" />
      </div>
      <div class="chips">
        <span v-for="(c, j) in s.chips" :key="c" :class="['chip', { on: j === s.pick }]">{{ c }}</span>
      </div>
    </div>
  </div>
</template>

<style scoped>
.ac {
  background: var(--c-surface);
  border: 1px solid var(--c-rule);
  border-radius: var(--r-lg);
  box-shadow: var(--shadow);
  padding: 1rem 1.2rem;
  display: flex;
  flex-direction: column;
  gap: 0.9rem;
}
.row + .row { border-top: 1px dashed var(--c-rule); padding-top: 0.9rem; }
.field { font-size: 1.05rem; line-height: 1.4; }
.next { color: var(--c-accent); font-weight: 650; }
.caret { display: inline-block; width: 2px; height: 1.1rem; margin-left: 2px; vertical-align: -0.15rem; background: var(--c-accent); }
.chips { display: grid; grid-template-columns: repeat(3, 1fr); gap: 0.4rem; margin-top: 0.5rem; }
.chip {
  text-align: center;
  padding: 0.25rem 0.5rem;
  border-radius: var(--r-sm);
  background: var(--c-sunken);
  color: var(--c-ink-soft);
  font-size: 0.9rem;
}
.chip.on { background: var(--c-accent); color: var(--c-accent-ink); font-weight: 600; }
</style>
