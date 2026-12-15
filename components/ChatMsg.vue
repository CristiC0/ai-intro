<script setup lang="ts">
/** One message inside <ChatWindow>. `from="you"` sits right on teal, `from="ai"` left on paper. */
withDefaults(defineProps<{ from?: 'you' | 'ai' }>(), { from: 'you' })
</script>

<template>
  <div :class="['msg', from]">
    <slot />
  </div>
</template>

<style scoped>
.msg { max-width: 85%; padding: 0.6rem 0.9rem; border-radius: var(--r-md); }
.msg :deep(p) { margin: 0 0 0.4rem; }
.msg :deep(p:last-child) { margin: 0; }
.msg :deep(ul), .msg :deep(ol) { margin: 0.2rem 0; }
.msg :deep(li) { margin: 0.1rem 0; }
.you {
  align-self: flex-end;
  background: var(--c-accent);
  color: var(--c-accent-ink);
  border-bottom-right-radius: 4px;
}
.you :deep(strong), .you :deep(em) { color: inherit; }
.ai {
  align-self: flex-start;
  background: var(--c-bg);
  border: 1px solid var(--c-rule);
  border-bottom-left-radius: 4px;
}
</style>
