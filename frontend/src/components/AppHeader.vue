<template>
  <header class="fixed top-0 left-0 right-0 z-50 glass-nav flex justify-between items-center px-6 h-16">
    <div class="flex items-center gap-3">
      <button
        v-if="showBack"
        @click="$emit('back')"
        class="hover:bg-primary/10 active:scale-90 transition-all p-2 rounded-full"
      >
        <span class="material-symbols-outlined text-primary">arrow_back</span>
      </button>
      <button
        v-else
        @click="handleMenu"
        @mousedown="menuPressed = true"
        @mouseup="menuPressed = false"
        @mouseleave="menuPressed = false"
        class="p-2 rounded-full transition-all duration-150"
        :class="menuPressed ? 'bg-primary/20 scale-90' : 'hover:bg-primary/10'"
      >
        <span
          class="material-symbols-outlined transition-all duration-150"
          :class="menuPressed ? 'text-primary scale-110' : 'text-primary'"
        >menu</span>
      </button>
      <h1 class="font-headline font-bold tracking-tight text-xl text-primary">{{ title }}</h1>
    </div>
    <div class="flex items-center gap-2">
      <button
        @click="handleSettings"
        @mousedown="settingsPressed = true"
        @mouseup="settingsPressed = false"
        @mouseleave="settingsPressed = false"
        class="p-2 rounded-full transition-all duration-150"
        :class="settingsPressed ? 'bg-primary/20 scale-90' : 'hover:bg-primary/10'"
        title="设置"
      >
        <span
          class="material-symbols-outlined transition-all duration-150"
          :class="settingsPressed ? 'text-primary scale-110' : 'text-outline hover:text-primary'"
        >settings</span>
      </button>
    </div>
  </header>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const menuPressed = ref(false)
const settingsPressed = ref(false)

withDefaults(
  defineProps<{ title: string; showBack?: boolean }>(),
  { showBack: false }
)

function handleSettings() {
  router.push('/settings')
}

function handleMenu() {
  // Open profile page for now, can be extended to a drawer menu
  router.push('/profile')
}

defineEmits<{
  menu: []
  settings: []
  back: []
}>()
</script>
