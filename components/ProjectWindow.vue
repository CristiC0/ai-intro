<script setup lang="ts">
/**
 * A brand-free mock of a chat assistant "project": name, standing instructions
 * (the slot), reference files and the chats inside it.
 */
withDefaults(defineProps<{ name: string; files?: string[]; chats?: string[] }>(), {
  files: () => [],
  chats: () => [],
})
</script>

<template>
  <div class="pw">
    <div class="bar">
      <span class="i-lucide-folder-open icon" />
      <span class="name">{{ name }}</span>
    </div>
    <div class="body">
      <div class="section">
        <div class="label"><span class="i-lucide-scroll-text" /> Instrucțiuni</div>
        <div class="instructions"><slot /></div>
      </div>
      <div v-if="files.length" class="section">
        <div class="label"><span class="i-lucide-paperclip" /> Fișiere</div>
        <div class="files">
          <span v-for="f in files" :key="f" class="file"><span class="i-lucide-file-text" />{{ f }}</span>
        </div>
      </div>
      <div v-if="chats.length" class="section">
        <div class="label"><span class="i-lucide-messages-square" /> Conversații</div>
        <div v-for="c in chats" :key="c" class="chat">{{ c }}</div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.pw {
  background: var(--c-surface);
  border: 1px solid var(--c-rule);
  border-radius: var(--r-lg);
  box-shadow: var(--shadow);
  overflow: hidden;
  font-size: 0.9rem;
}
.bar { display: flex; align-items: center; gap: 0.55rem; padding: 0.7rem 1rem; border-bottom: 1px solid var(--c-rule); }
.icon { color: var(--c-accent); font-size: 1.1rem; }
.name { font-family: var(--f-display); font-weight: 700; font-size: 1rem; }
.body { padding: 0.8rem 1rem 1rem; display: flex; flex-direction: column; gap: 0.8rem; }
.label {
  display: flex;
  align-items: center;
  gap: 0.35rem;
  font-size: 0.68rem;
  font-weight: 700;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--c-accent);
  margin-bottom: 0.35rem;
}
.instructions {
  background: var(--c-bg);
  border: 1px solid var(--c-rule);
  border-radius: var(--r-sm);
  padding: 0.6rem 0.8rem;
  line-height: 1.45;
  color: var(--c-ink-soft);
}
.instructions :deep(p) { margin: 0 0 0.3rem; }
.instructions :deep(p:last-child) { margin: 0; }
.instructions :deep(ul) { margin: 0; padding-left: 1.1em; }
.instructions :deep(li) { margin: 0.1rem 0; }
.files { display: flex; flex-wrap: wrap; gap: 0.4rem; }
.file {
  display: inline-flex;
  align-items: center;
  gap: 0.3rem;
  background: var(--c-accent-soft);
  color: var(--c-ink);
  border-radius: var(--r-pill);
  padding: 0.2rem 0.65rem;
  font-size: 0.82rem;
}
.file span { color: var(--c-accent); }
.chat { padding: 0.35rem 0; border-bottom: 1px solid var(--c-rule); color: var(--c-ink-soft); }
.chat:last-child { border-bottom: 0; }
</style>
