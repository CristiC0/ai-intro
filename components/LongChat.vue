<script setup lang="ts">
/**
 * Why long chats get worse: a column of messages where the start and the end stay
 * sharp and the middle fades. Illustration of the "lost in the middle" effect.
 */
const rows = [100, 90, 65, 40, 25, 22, 35, 60, 88, 100]
</script>

<template>
  <div class="lc">
    <div class="msgs">
      <div
        v-for="(o, i) in rows"
        :key="i"
        :class="['m', i % 2 ? 'ai' : 'you']"
        :style="{ opacity: o / 100, width: `${50 + ((i * 17) % 40)}%` }"
      />
    </div>
    <div class="tags">
      <span class="ok">Începutul: reținut</span>
      <span class="lost">Mijlocul: se pierde</span>
      <span class="ok">Finalul: reținut</span>
    </div>
  </div>
</template>

<style scoped>
.lc {
  display: grid;
  grid-template-columns: 1fr auto;
  gap: 1.2rem;
  background: var(--c-surface);
  border: 1px solid var(--c-rule);
  border-radius: var(--r-lg);
  box-shadow: var(--shadow);
  padding: 1.1rem 1.3rem;
}
.msgs { display: flex; flex-direction: column; gap: 0.5rem; }
.m { height: 16px; border-radius: var(--r-pill); }
.you { align-self: flex-end; background: var(--c-accent); }
.ai { align-self: flex-start; background: var(--c-rule); }
.tags { display: flex; flex-direction: column; justify-content: space-between; font-size: 0.9rem; font-weight: 600; }
.ok { color: var(--c-good); }
.lost { color: var(--c-bad); }
</style>
