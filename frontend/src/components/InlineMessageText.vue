<script setup>
import { computed, ref } from 'vue'
import { splitInlineEmoji } from '@/lib/inlineEmoji'
import { highlightText } from '@/lib/highlight'

const props = defineProps({ text: String, query: { type: String, default: '' } })
const parts = computed(() => splitInlineEmoji(props.text))
const failed = ref(new Set())
</script>

<template>
  <span><template v-for="(part, index) in parts" :key="index"><img
    v-if="part.src && !failed.has(part.src)"
    class="inline-emoji"
    :class="{ 'inline-emoji-match': query && part.text.toLowerCase().includes(query.toLowerCase()) }"
    :src="part.src" :alt="part.text" :title="part.text"
    @error="failed.add(part.src)"
  /><span v-else v-html="highlightText(part.text, query)"></span></template></span>
</template>

<style scoped>
.inline-emoji { display: inline-block; width: 1.6em; height: 1.6em; vertical-align: middle; object-fit: contain; }
.inline-emoji-match { background: var(--highlight); border-radius: 3px; }
</style>
