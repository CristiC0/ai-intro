<script setup lang="ts">
/**
 * Opening slide. Title and subtitle come from the slide's markdown;
 * `kicker` sits above the title, `footer` (org, date) at the bottom left.
 */
defineProps<{ kicker?: string; footer?: string }>()
</script>

<template>
  <div class="slidev-layout layout-cover">
    <Ripple class="ripple" :rings="7" />
    <div class="content">
      <div v-if="kicker" class="kicker mb-4">{{ kicker }}</div>
      <slot />
    </div>
    <div v-if="footer" class="footer">
      <span class="dot" />
      {{ footer }}
    </div>
  </div>
</template>

<style scoped>
.layout-cover {
  position: relative;
  overflow: hidden;
  padding: 3.5rem 4rem;
  display: flex;
  flex-direction: column;
  justify-content: center;
  background:
    radial-gradient(120% 90% at 100% 0%, var(--c-accent-soft) 0%, transparent 60%),
    var(--c-bg);
}
.ripple {
  position: absolute;
  right: -170px;
  top: 50%;
  translate: 0 -50%;
  width: 560px;
  height: 560px;
}
.content { position: relative; max-width: 34rem; }
.content :deep(h1) { font-size: 3.2rem; line-height: 1.05; margin-bottom: 1rem; }
.content :deep(p) { font-size: 1.3rem; color: var(--c-ink-soft); }
.footer {
  position: absolute;
  left: 4rem;
  bottom: 2.2rem;
  display: flex;
  align-items: center;
  gap: 0.6rem;
  font-size: 0.85rem;
  color: var(--c-muted);
  letter-spacing: 0.02em;
}
.dot { width: 8px; height: 8px; border-radius: 50%; background: var(--c-aqua); }
</style>
