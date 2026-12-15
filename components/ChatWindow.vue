<script setup lang="ts">
/**
 * A generic chat assistant window. Fill it with <ChatMsg> children.
 * Deliberately brand-free: the course teaches the habit, not one product.
 */
withDefaults(defineProps<{ title?: string; input?: string }>(), {
  title: 'Asistent AI',
  input: 'Scrie un mesaj…',
})
</script>

<template>
  <div class="chat">
    <div class="bar">
      <span class="avatar"><span class="i-lucide-sparkles" /></span>
      <span class="title">{{ title }}</span>
    </div>
    <div class="body"><slot /></div>
    <div class="input">
      <span class="placeholder">{{ input }}</span>
      <span class="send"><span class="i-lucide-arrow-up" /></span>
    </div>
  </div>
</template>

<style scoped>
.chat {
  background: var(--c-surface);
  border: 1px solid var(--c-rule);
  border-radius: var(--r-lg);
  box-shadow: var(--shadow);
  overflow: hidden;
  font-size: 0.95rem;
  line-height: 1.5;
}
.bar {
  display: flex;
  align-items: center;
  gap: 0.6rem;
  padding: 0.7rem 1rem;
  border-bottom: 1px solid var(--c-rule);
}
.avatar {
  display: grid;
  place-items: center;
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background: var(--c-accent-soft);
  color: var(--c-accent);
  font-size: 0.9rem;
}
.title { font-weight: 600; font-size: 0.9rem; }
.body { padding: 1rem; display: flex; flex-direction: column; gap: 0.75rem; }
.input {
  margin: 0 1rem 1rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border: 1px solid var(--c-rule);
  border-radius: var(--r-pill);
  padding: 0.4rem 0.4rem 0.4rem 1rem;
  color: var(--c-muted);
  font-size: 0.85rem;
}
.send {
  display: grid;
  place-items: center;
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background: var(--c-accent);
  color: var(--c-accent-ink);
}
</style>
