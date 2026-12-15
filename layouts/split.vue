<script setup lang="ts">
/**
 * Title on top, two columns below.
 *   default slot  → kicker-free heading area (`#` title, short lead)
 *   ::left:: / ::right:: → the two columns
 * `ratio` sets the left share as a fraction string: '1/2' (default), '2/5', '3/5'.
 */
const props = withDefaults(defineProps<{ kicker?: string; ratio?: string }>(), { ratio: '1/2' })
const [a, b] = props.ratio.split('/').map(Number)
const cols = `${a}fr ${b - a}fr`
</script>

<template>
  <div class="slidev-layout layout-split">
    <div v-if="kicker" class="kicker mb-2">{{ kicker }}</div>
    <div class="head"><slot /></div>
    <div class="cols" :style="{ gridTemplateColumns: cols }">
      <div class="col"><slot name="left" /></div>
      <div class="col"><slot name="right" /></div>
    </div>
  </div>
</template>

<style scoped>
.layout-split {
  padding: 2.6rem 3.5rem 3rem;
  display: flex;
  flex-direction: column;
}
.cols { flex: 1; display: grid; gap: 1.75rem; align-items: center; margin-top: 0.5rem; padding-bottom: 1rem; }
.col { min-width: 0; }
</style>
