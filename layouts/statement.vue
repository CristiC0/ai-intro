<script setup lang="ts">
/** One idea the room should remember. Big type, centred, a thin aqua rule above. */
defineProps<{ kicker?: string }>()
</script>

<template>
  <div class="slidev-layout layout-statement">
    <div class="inner">
      <div v-if="kicker" class="kicker mb-4">{{ kicker }}</div>
      <div class="rule" />
      <slot />
    </div>
  </div>
</template>

<style scoped>
.layout-statement { display: grid; place-items: center; padding: 3rem 5rem; text-align: center; }
.inner { max-width: 46rem; }
.rule { width: 56px; height: 4px; border-radius: 2px; background: var(--c-aqua); margin: 0 auto 1.4rem; }
.inner :deep(h1) { font-size: 2.8rem; line-height: 1.12; }
.inner :deep(p) { font-size: 1.3rem; color: var(--c-ink-soft); }
</style>
