<script setup lang="ts">
/** Standard content slide: optional kicker above the slide's own `#` title. */
defineProps<{ kicker?: string }>()
</script>

<template>
  <div class="slidev-layout layout-default">
    <div v-if="kicker" class="kicker mb-2">{{ kicker }}</div>
    <slot />
  </div>
</template>

<style scoped>
.layout-default {
  padding: 2.6rem 3.5rem 3rem;
  display: flex;
  flex-direction: column;
}
/*
 * Title pinned to the top, the body centred in the space left below it: the element
 * after h1 and an empty ::after spacer share the free space. A spacer rather than
 * `:last-child`, because the last child is often an absolutely positioned <Source>.
 */
.layout-default > :deep(h1 + *) { margin-top: auto; }
.layout-default::after { content: ''; margin-bottom: auto; }
</style>
