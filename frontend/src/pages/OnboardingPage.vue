<template>
  <div class="page-container px-6 max-w-lg mx-auto relative">
    <AppHeader title="节律执行助手" @settings="router.push('/settings')" />
    <div class="pt-8 pb-4">
      <!-- Progress Steps -->
      <div class="flex items-center justify-center gap-4 mb-8">
        <div v-for="(_, i) in 3" :key="i" class="flex flex-col items-center gap-2">
          <div
            class="w-1.5 h-1.5 rounded-full"
            :class="i === 0 ? 'bg-primary shadow-[0_0_8px_rgba(76,215,246,0.8)]' : 'bg-surface-container-highest'"
          ></div>
          <span class="font-label text-[10px] tracking-widest uppercase" :class="i === 0 ? 'text-primary font-bold' : 'text-outline'">
            {{ ['角色', '目标', '偏好'][i] }}
          </span>
        </div>
      </div>

      <div class="mb-10">
        <span class="font-label text-primary text-[11px] tracking-[0.2em] font-bold uppercase block mb-3">ONBOARDING 01</span>
        <h2 class="font-headline text-[32px] leading-tight font-extrabold tracking-tight text-on-surface">
          你希望 AI 超能助手<br />帮你做什么？
        </h2>
      </div>

      <!-- Role Cards -->
      <div class="grid grid-cols-2 gap-4 mb-10">
        <div
          v-for="role in roles"
          :key="role.id"
          @click="selectedRole = role.id"
          class="h-[120px] rounded-2xl flex flex-col justify-center items-center p-4 text-center cursor-pointer transition-all"
          :class="selectedRole === role.id
            ? 'gradient-border-active'
            : 'bg-surface-container-low hover:bg-surface-container-high'"
        >
          <span
            class="material-symbols-outlined mb-2 text-3xl"
            :class="selectedRole === role.id ? 'text-primary' : 'text-outline'"
            :style="selectedRole === role.id ? { fontVariationSettings: '\'FILL\' 1' } : {}"
          >{{ role.icon }}</span>
          <h3 class="font-headline text-[15px] font-bold text-on-surface">{{ role.name }}</h3>
          <p class="font-body text-[11px] text-outline mt-1">{{ role.desc }}</p>
        </div>
      </div>
    </div>

    <!-- CTA -->
    <div class="mt-auto pt-8 pb-4">
      <button
        @click="handleNext"
        :disabled="saving"
        class="w-full py-4 rounded-[12px] signature-gradient text-on-primary font-headline font-bold text-[16px] flex items-center justify-center gap-2 ambient-glow active:scale-[0.98] transition-all disabled:opacity-40"
      >
        <span v-if="saving" class="material-symbols-outlined animate-spin">progress_activity</span>
        {{ saving ? '保存中...' : '下一步' }}
        <span v-if="!saving" class="material-symbols-outlined text-[20px]">arrow_forward</span>
      </button>
      <p class="mt-4 text-center font-body text-[12px] text-outline">
        你可以随时在设置中更改你的角色定位
      </p>
    </div>
    <BottomNav />
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { userApi } from '@/services/api'
import { useToast } from '@/composables/useToast'

const router = useRouter()
const authStore = useAuthStore()
const toast = useToast()
const saving = ref(false)

const selectedRole = ref('creator')

const roles = [
  { id: 'creator', name: '内容创作者', icon: 'edit_note', desc: '文案/视频/灵感' },
  { id: 'knowledge', name: '知识工作者', icon: 'auto_stories', desc: '研究/整理/分析' },
  { id: 'growth', name: '成长焦虑者', icon: 'track_changes', desc: '习惯/效率/规划' },
  { id: 'dev', name: '开发者', icon: 'terminal', desc: '代码/逻辑/部署' },
]

async function handleNext() {
  if (saving.value) return
  saving.value = true
  try {
    await authStore.updateMe({ role: selectedRole.value })
    // Mark profile as complete
    await userApi.updateMe({ role: selectedRole.value, profile_complete: true })
    router.push('/')
  } catch {
    toast.error('保存失败，请重试')
  } finally {
    saving.value = false
  }
}
</script>

<style scoped>
.gradient-border-active {
  position: relative;
  background: #1b1b20;
  border-radius: 12px;
}
.gradient-border-active::before {
  content: "";
  position: absolute;
  inset: -2px;
  border-radius: 14px;
  padding: 2px;
  background: linear-gradient(135deg, #06b6d4 0%, #8b5cf6 100%);
  -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
  -webkit-mask-composite: xor;
  mask-composite: exclude;
  pointer-events: none;
}
</style>
