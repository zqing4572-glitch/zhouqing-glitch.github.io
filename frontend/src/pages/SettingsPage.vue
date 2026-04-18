<template>
  <div class="page-container px-6 max-w-lg mx-auto">
    <AppHeader title="设置" showBack @back="router.push('/profile')" />

    <div class="pt-6 space-y-6">

      <!-- Theme Section -->
      <section>
        <h3 class="font-label text-[10px] uppercase tracking-[0.2em] text-outline px-2 mb-3">外观</h3>
        <div class="bg-surface-container-low rounded-3xl overflow-hidden divide-y divide-white/5">
          <div
            v-for="(opt, i) in themeOptions"
            :key="opt.value"
            class="flex items-center justify-between px-5 py-4 cursor-pointer hover:bg-white/5 transition-colors"
            :class="i < themeOptions.length - 1 ? '' : ''"
            @click="setTheme(opt.value)"
          >
            <div class="flex items-center gap-4">
              <span class="material-symbols-outlined text-primary/80">{{ opt.icon }}</span>
              <div>
                <p class="font-body text-sm font-medium text-on-surface">{{ opt.label }}</p>
                <p class="font-label text-[10px] text-outline mt-0.5">{{ opt.desc }}</p>
              </div>
            </div>
            <div class="w-5 h-5 rounded-full border-2 flex items-center justify-center"
              :class="currentTheme === opt.value ? 'border-primary bg-primary' : 'border-outline'">
              <span v-if="currentTheme === opt.value" class="material-symbols-outlined text-on-primary" style="font-size:12px">check</span>
            </div>
          </div>
        </div>
      </section>

      <!-- Dark Mode Toggle -->
      <section>
        <h3 class="font-label text-[10px] uppercase tracking-[0.2em] text-outline px-2 mb-3">快捷开关</h3>
        <div class="bg-surface-container-low rounded-3xl p-5 flex items-center justify-between">
          <div class="flex items-center gap-4">
            <span class="material-symbols-outlined text-secondary">dark_mode</span>
            <div>
              <p class="font-body text-sm font-medium text-on-surface">深色模式</p>
              <p class="font-label text-[10px] text-outline mt-0.5">当前：{{ isDark ? '已开启' : '已关闭' }}</p>
            </div>
          </div>
          <button
            class="relative w-12 h-7 rounded-full transition-colors duration-300"
            :class="isDark ? 'bg-primary' : 'bg-surface-container-high'"
            @click="toggleDark"
          >
            <span
              class="absolute top-1 w-5 h-5 rounded-full bg-white shadow transition-transform duration-300"
              :class="isDark ? 'translate-x-6' : 'translate-x-1'"
            ></span>
          </button>
        </div>
      </section>

      <!-- Accent Color -->
      <section>
        <h3 class="font-label text-[10px] uppercase tracking-[0.2em] text-outline px-2 mb-3">主题色</h3>
        <div class="bg-surface-container-low rounded-3xl p-5">
          <div class="flex gap-3 flex-wrap">
            <button
              v-for="color in accentColors"
              :key="color.value"
              class="w-10 h-10 rounded-full border-2 transition-transform active:scale-90"
              :class="currentAccent === color.value ? 'border-white scale-110' : 'border-transparent'"
              :style="{ background: color.value }"
              @click="setAccent(color.value)"
              :title="color.name"
            ></button>
          </div>
          <p class="font-label text-[10px] text-outline mt-3">选择应用的主题色调</p>
        </div>
      </section>

    </div>

    <BottomNav />
  </div>
</template>

<script setup lang="ts">
import AppHeader from '@/components/AppHeader.vue'
import BottomNav from '@/components/BottomNav.vue'
import { useRouter } from 'vue-router'
import { ref, onMounted } from 'vue'

const router = useRouter()

const currentTheme = ref('dark')
const isDark = ref(true)
const currentAccent = ref('#4cd7f6')

const themeOptions = [
  { value: 'dark', label: '深色模式', desc: '适合夜间使用，保护眼睛', icon: 'dark_mode' },
  { value: 'light', label: '浅色模式', desc: '适合白天使用', icon: 'light_mode' },
  { value: 'system', label: '跟随系统', desc: '自动匹配设备设置', icon: 'contrast' },
]

const accentColors = [
  { value: '#4cd7f6', name: '冰川蓝' },
  { value: '#8b5cf6', name: '梦幻紫' },
  { value: '#10b981', name: '翡翠绿' },
  { value: '#f59e0b', name: '琥珀橙' },
  { value: '#ef4444', name: '珊瑚红' },
  { value: '#ec4899', name: '樱花粉' },
]

onMounted(() => {
  const saved = localStorage.getItem('theme-mode') || 'dark'
  currentTheme.value = saved
  isDark.value = saved !== 'light'
  const accent = localStorage.getItem('theme-accent') || '#4cd7f6'
  currentAccent.value = accent
  applyAccent(accent)
})

function setTheme(value: string) {
  currentTheme.value = value
  isDark.value = value !== 'light'
  localStorage.setItem('theme-mode', value)
  if (value === 'system') {
    const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches
    document.documentElement.classList.toggle('dark', prefersDark)
  } else {
    document.documentElement.classList.toggle('dark', value === 'dark')
  }
}

function toggleDark() {
  setTheme(isDark.value ? 'light' : 'dark')
}

function setAccent(value: string) {
  currentAccent.value = value
  localStorage.setItem('theme-accent', value)
  applyAccent(value)
}

function applyAccent(hex: string) {
  document.documentElement.style.setProperty('--color-primary', hex)
  document.documentElement.style.setProperty('--color-primary-r', String(parseInt(hex.slice(1, 3), 16)))
  document.documentElement.style.setProperty('--color-primary-g', String(parseInt(hex.slice(3, 5), 16)))
  document.documentElement.style.setProperty('--color-primary-b', String(parseInt(hex.slice(5, 7), 16)))
}
</script>
