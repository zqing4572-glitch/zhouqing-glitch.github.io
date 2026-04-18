<template>
  <div class="page-container px-6 max-w-lg mx-auto">
    <AppHeader title="语言选择" showBack @back="router.push('/profile')" />

    <div class="pt-6 space-y-6">

      <p class="font-body text-sm text-outline px-2">选择应用界面显示的语言，设置将立即生效。</p>

      <section>
        <h3 class="font-label text-[10px] uppercase tracking-[0.2em] text-outline px-2 mb-3">已支持的语言</h3>
        <div class="bg-surface-container-low rounded-3xl overflow-hidden divide-y divide-white/5">
          <div
            v-for="lang in languages"
            :key="lang.code"
            class="flex items-center justify-between px-5 py-4 cursor-pointer hover:bg-white/5 transition-colors"
            @click="setLanguage(lang.code)"
          >
            <div class="flex items-center gap-4">
              <span class="text-2xl">{{ lang.flag }}</span>
              <div>
                <p class="font-body text-sm font-medium text-on-surface">{{ lang.name }}</p>
                <p class="font-label text-[10px] text-outline mt-0.5">{{ lang.nativeName }}</p>
              </div>
            </div>
            <div class="w-5 h-5 rounded-full border-2 flex items-center justify-center"
              :class="currentLang === lang.code ? 'border-primary bg-primary' : 'border-outline'">
              <span v-if="currentLang === lang.code" class="material-symbols-outlined text-on-primary" style="font-size:12px">check</span>
            </div>
          </div>
        </div>
      </section>

      <section>
        <h3 class="font-label text-[10px] uppercase tracking-[0.2em] text-outline px-2 mb-3">功能说明</h3>
        <div class="bg-surface-container-low rounded-3xl p-5 space-y-3">
          <div class="flex items-start gap-3">
            <span class="material-symbols-outlined text-primary text-lg mt-0.5">info</span>
            <div class="space-y-1">
              <p class="font-body text-xs text-on-surface/80">界面语言</p>
              <p class="font-label text-[10px] text-outline">控制应用菜单、按钮、提示文字的显示语言</p>
            </div>
          </div>
          <div class="flex items-start gap-3">
            <span class="material-symbols-outlined text-secondary text-lg mt-0.5">translate</span>
            <div class="space-y-1">
              <p class="font-body text-xs text-on-surface/80">AI 内容不受影响</p>
              <p class="font-label text-[10px] text-outline">AI 生成的目标、计划、复盘内容保持原有语言</p>
            </div>
          </div>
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
import { useToast } from '@/composables/useToast'

const router = useRouter()
const toast = useToast()

const currentLang = ref('zh-CN')

const languages = [
  { code: 'zh-CN', name: '简体中文', nativeName: '简体中文', flag: '🇨🇳' },
  { code: 'zh-TW', name: '繁体中文', nativeName: '繁體中文', flag: '🇹🇼' },
  { code: 'en-US', name: 'English', nativeName: 'English', flag: '🇺🇸' },
  { code: 'ja-JP', name: '日本語', nativeName: '日本語', flag: '🇯🇵' },
]

onMounted(() => {
  currentLang.value = localStorage.getItem('app-lang') || 'zh-CN'
})

function setLanguage(code: string) {
  currentLang.value = code
  localStorage.setItem('app-lang', code)
  toast.success('语言已切换')
}
</script>
