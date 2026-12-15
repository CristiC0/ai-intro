<script setup lang="ts">
/** A question put to the room: one question, large, nothing else on the slide. */
defineProps<{ kicker?: string }>()
</script>

<template>
  <div class="slidev-layout layout-question">
    <div class="bubble">
      <div class="icon i-lucide-message-circle-question" />
      <div v-if="kicker" class="kicker mb-3">{{ kicker }}</div>
      <slot />
    </div>
  </div>
</template>

<style scoped>
.layout-question {
  display: grid;
  place-items: center;
  padding: 3rem;
  background:
    radial-gradient(70% 70% at 50% 50%, var(--c-accent-soft) 0%, transparent 70%),
    var(--c-bg);
}
.bubble {
  position: relative;
  max-width: 44rem;
  background: var(--c-surface);
  border: 1px solid var(--c-rule);
  border-radius: var(--r-lg);
  box-shadow: var(--shadow);
  padding: 2.6rem 3rem 2.4rem;
  text-align: center;
}
.bubble::after {
  content: '';
  position: absolute;
  left: 50%;
  bottom: -11px;
  width: 22px;
  height: 22px;
  background: var(--c-surface);
  border-right: 1px solid var(--c-rule);
  border-bottom: 1px solid var(--c-rule);
  translate: -50% 0;
  rotate: 45deg;
}
.icon {
  font-size: 2rem;
  color: var(--c-accent);
  margin: 0 auto 0.8rem;
}
.bubble :deep(h1) { font-size: 2.5rem; margin: 0; }
</style>
