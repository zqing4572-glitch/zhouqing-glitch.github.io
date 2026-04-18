<template>
  <nav class="fixed bottom-0 left-0 right-0 z-50 glass-nav rounded-t-[32px] shadow-[0_-4px_24px_rgba(76,215,246,0.08)] flex justify-around items-center h-20 px-4 pb-safe">
    <router-link
      v-for="tab in tabs"
      :key="tab.label"
      :to="tab.path"
      class="flex flex-col items-center justify-center transition-all"
      :class="[
        isActive(tab.path)
          ? 'text-primary bg-primary/10 rounded-2xl px-3 py-1.5'
          : 'text-outline hover:text-primary'
      ]"
    >
      <span
        class="material-symbols-outlined mb-1"
        :style="isActive(tab.path) ? { fontVariationSettings: '\'FILL\' 1, \'wght\' 400' } : {}"
      >{{ tab.icon }}</span>
      <span class="font-label text-[10px] uppercase tracking-widest">{{ tab.label }}</span>
    </router-link>
  </nav>
</template>

<script setup lang="ts">
import { useRoute } from 'vue-router'

const route = useRoute()

const tabs = [
  { label: '首页', path: '/', icon: 'home_app_logo' },
  { label: '任务', path: '/tasks', icon: 'task_alt' },
  { label: '成长', path: '/growth', icon: 'query_stats' },
  { label: '提醒', path: '/reminders', icon: 'notifications' },
  { label: '我的', path: '/profile', icon: 'person' },
]

function isActive(path: string) {
  return route.path === path
}
</script>
