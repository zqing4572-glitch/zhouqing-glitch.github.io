<template>
  <div class="page-container px-6 max-w-lg mx-auto">
    <AppHeader title="节律执行助手" @settings="router.push('/settings')" />
    <!-- Loading Skeleton -->
    <div v-if="pageLoading" class="pt-6 space-y-8 animate-pulse">
      <div class="glass-card rounded-3xl p-6 flex items-center gap-5">
        <div class="w-20 h-20 rounded-full bg-white/10"></div>
        <div class="flex-1 space-y-2">
          <div class="h-5 w-32 bg-white/10 rounded"></div>
          <div class="h-3 w-24 bg-white/10 rounded"></div>
        </div>
      </div>
      <div class="grid grid-cols-3 gap-3">
        <div v-for="i in 3" :key="i" class="bg-surface-container-low rounded-2xl p-4 h-20"></div>
      </div>
      <div class="space-y-6">
        <div v-for="i in 3" :key="i" class="space-y-3">
          <div class="h-3 w-20 bg-white/10 rounded ml-2"></div>
          <div class="bg-surface-container-low rounded-3xl overflow-hidden divide-y divide-white/5">
            <div v-for="j in 3" :key="j" class="flex items-center justify-between px-5 py-4">
              <div class="flex items-center gap-4">
                <div class="w-6 h-6 bg-white/10 rounded"></div>
                <div class="h-4 w-20 bg-white/10 rounded"></div>
              </div>
              <div class="w-4 h-4 bg-white/10 rounded"></div>
            </div>
          </div>
        </div>
      </div>
    </div>
    <!-- User Profile Card -->
    <div v-if="!pageLoading" class="pt-6 space-y-8">
      <div class="glass-card rounded-3xl p-6 flex items-center gap-5 border border-white/5">
        <div class="relative">
          <div class="w-20 h-20 rounded-full overflow-hidden border-2 border-primary/30 p-1">
            <img class="w-full h-full rounded-full object-cover" :src="avatarPreview || defaultAvatar" alt="avatar" />
          </div>
          <div class="absolute -bottom-1 -right-1 bg-gradient-to-br from-cyan-400 to-purple-600 rounded-full p-1 border-2 border-background">
            <span class="material-symbols-outlined text-[14px] text-white" style="font-variation-settings:'FILL'1">verified</span>
          </div>
        </div>
        <div class="flex flex-col gap-1">
          <div class="flex items-center gap-2">
            <h2 class="font-headline font-extrabold text-2xl tracking-tight">{{ editForm.nickname || '新用户' }}</h2>
            <span class="text-[10px] px-2 py-0.5 rounded-full bg-primary/10 text-primary border border-primary/20 font-label uppercase tracking-wider">Pro</span>
          </div>
          <p class="text-on-surface-variant font-body text-xs opacity-70">UID: {{ authStore.user?.id?.slice(0, 8) || '------' }}</p>
        </div>
        <button @click="showEditModal = true" class="ml-auto w-10 h-10 rounded-xl bg-surface-container-high flex items-center justify-center hover:bg-primary/10 transition-colors">
          <span class="material-symbols-outlined text-outline">edit</span>
        </button>
      </div>

      <!-- Stats Row -->
      <div class="grid grid-cols-3 gap-3">
        <div v-for="stat in stats" :key="stat.label"
          class="bg-surface-container-low rounded-2xl p-4 flex flex-col items-center justify-center gap-1">
          <span class="font-headline font-bold text-xl" :class="stat.color">{{ stat.value }}</span>
          <span class="text-[10px] text-on-surface-variant font-label uppercase tracking-widest">{{ stat.label }}</span>
        </div>
      </div>

      <!-- Lists -->
      <div class="space-y-6">
        <section v-for="section in sections" :key="section.title">
          <h3 class="font-label text-[10px] uppercase tracking-[0.2em] text-on-surface-variant/50 px-2 mb-3">{{ section.title }}</h3>
          <div class="bg-surface-container-low rounded-3xl overflow-hidden">
            <div
              v-for="(item, i) in section.items"
              :key="item.label"
              class="flex items-center justify-between px-5 py-4 hover:bg-white/5 transition-colors group cursor-pointer"
              :class="i < section.items.length - 1 ? 'border-b border-white/5' : ''"
              @click="handleItemClick(item)"
            >
              <div class="flex items-center gap-4">
                <span class="material-symbols-outlined" :class="item.iconColor">{{ item.icon }}</span>
                <span class="font-body text-sm font-medium text-on-surface">{{ item.label }}</span>
              </div>
              <span v-if="'value' in item && item.value" class="text-xs text-on-surface-variant/60 mr-1">{{ item.value }}</span>
              <span class="material-symbols-outlined text-on-surface-variant/40 group-hover:translate-x-1 transition-transform">chevron_right</span>
            </div>
          </div>
        </section>
      </div>

      <!-- Logout -->
      <button @click="handleLogout" class="w-full py-4 rounded-[20px] bg-error-container/20 border border-error/20 text-error font-body font-bold text-sm tracking-wide active:scale-95 duration-200">
        退出登录
      </button>
    </div>

    <!-- Edit Profile Modal -->
    <div v-if="showEditModal" class="fixed inset-0 z-50 flex items-center justify-center bg-black/50 backdrop-blur-sm" @click.self="showEditModal = false">
      <div class="w-full max-w-lg bg-surface-container rounded-3xl p-6 animate-slide-up mx-6">
        <div class="flex justify-between items-center mb-6">
          <h3 class="font-headline font-bold text-xl">编辑个人资料</h3>
          <button @click="showEditModal = false" class="p-2 rounded-full hover:bg-white/5">
            <span class="material-symbols-outlined text-outline">close</span>
          </button>
        </div>
        <div class="space-y-5">
          <!-- Avatar Preview -->
          <div class="flex justify-center">
            <div class="w-20 h-20 rounded-full overflow-hidden border-2 border-primary/30">
              <img class="w-full h-full object-cover" :src="avatarPreview || defaultAvatar" alt="avatar" />
            </div>
          </div>
          <div>
            <label class="font-label text-[10px] uppercase tracking-widest text-outline block mb-2">头像 URL</label>
            <input v-model="editForm.avatar" type="text" placeholder="https://..."
              class="w-full bg-surface-container-low px-5 py-4 rounded-2xl text-on-surface placeholder:text-outline focus:outline-none focus:ring-2 focus:ring-primary/30" />
          </div>
          <div>
            <label class="font-label text-[10px] uppercase tracking-widest text-outline block mb-2">昵称</label>
            <input v-model="editForm.nickname" type="text" placeholder="你的昵称"
              class="w-full bg-surface-container-low px-5 py-4 rounded-2xl text-on-surface placeholder:text-outline focus:outline-none focus:ring-2 focus:ring-primary/30" />
          </div>
          <div class="flex gap-3 pt-2">
            <button @click="showEditModal = false"
              class="flex-1 py-4 rounded-2xl border border-outline text-outline font-bold flex items-center justify-center gap-2 transition-colors hover:bg-surface-container-high">
              <span class="material-symbols-outlined">close</span>
              取消
            </button>
            <button @click="handleSaveProfile" :disabled="saving"
              class="flex-1 py-4 signature-gradient rounded-2xl text-on-primary font-bold flex items-center justify-center gap-2 active:scale-95 transition-transform disabled:opacity-40">
              <span v-if="saving" class="material-symbols-outlined animate-spin">progress_activity</span>
              <span v-else class="material-symbols-outlined">check</span>
              {{ saving ? '保存中...' : '确认' }}
            </button>
          </div>
        </div>
      </div>
    </div>

    <BottomNav />
  </div>
</template>

<script setup lang="ts">
import AppHeader from '@/components/AppHeader.vue'
import BottomNav from '@/components/BottomNav.vue'
import { useRewardStore } from '@/stores/rewards'
import { useAuthStore } from '@/stores/auth'
import { useRouter } from 'vue-router'
import { useToast } from '@/composables/useToast'
import { ref, computed, onMounted } from 'vue'

const rewardStore = useRewardStore()
const authStore = useAuthStore()
const router = useRouter()
const toast = useToast()

const pageLoading = ref(true)
const showEditModal = ref(false)
const saving = ref(false)
const defaultAvatar = 'https://lh3.googleusercontent.com/aida-public/AB6AXuCZxdJaRzN8kLSKAcJlWsYRHBffMzmHBQm2G28DCSR51nopH3gxR0iFnXe0T7lfFMMZq7zZ6UItFZVaQ3362EdhKqG0fzdy26TMnFXruV7FPIGwqhF9GXz6FKqHrxruZwKWJ8OAvmHukn8nJJCoGfCgadQDkkjzgRyCsENiLAx3hYZNf30AQxAdMI-BX4HAs6k8KcQkxg-9GDbNvcIoGCkdi4pn257PuFiQXbZUlNluwbTTC4zpT6cj8H_06o-25dzniEtjBXYNjj3N'

const editForm = ref({ nickname: '', avatar: '' })

const avatarPreview = computed(() => {
  return editForm.value.avatar || authStore.user?.avatar || defaultAvatar
})

onMounted(async () => {
  try {
    await Promise.all([
      authStore.fetchMe(),
      rewardStore.init(),
    ])
  } finally {
    pageLoading.value = false
  }
})

const stats = computed(() => [
  { label: '积分', value: rewardStore.points, color: 'text-primary' },
  { label: '勋章', value: rewardStore.achievements.filter((a: any) => a.unlocked).length, color: 'text-secondary' },
  { label: '连续天数', value: rewardStore.streak, color: 'text-tertiary' },
])

function handleItemClick(item: { label: string; action?: string }) {
  if (item.action === 'edit-profile') {
    editForm.value = {
      nickname: authStore.user?.nickname || '',
      avatar: authStore.user?.avatar || '',
    }
    showEditModal.value = true
  } else if (item.action === 'reminders') {
    router.push('/reminders')
  } else if (item.action === 'achievement') {
    router.push('/achievement')
  } else if (item.action === 'logout') {
    handleLogout()
  } else if (item.action === 'theme') {
    router.push('/settings')
  } else if (item.action === 'language') {
    router.push('/language')
  } else if (item.action === 'feedback') {
    router.push('/feedback')
  } else if (item.action === 'about') {
    router.push('/about')
  } else {
    toast.info(`${item.label} 功能开发中`)
  }
}

function handleLogout() {
  if (!confirm('确认退出登录？')) return
  authStore.logout()
  router.push('/login')
  toast.success('已退出登录')
}

async function handleSaveProfile() {
  saving.value = true
  try {
    const data: any = {}
    if (editForm.value.nickname) data.nickname = editForm.value.nickname
    if (editForm.value.avatar) data.avatar = editForm.value.avatar
    await authStore.updateMe(data)
    showEditModal.value = false
    toast.success('资料已更新')
  } catch {
    toast.error('保存失败')
  } finally {
    saving.value = false
  }
}

const sections = [
  {
    title: '账号安全',
    items: [
      { label: '个人资料', icon: 'person_outline', iconColor: 'text-primary/80', action: 'edit-profile' },
      { label: '提醒中心', icon: 'notifications', iconColor: 'text-primary/80', action: 'reminders' },
      { label: '成就中心', icon: 'emoji_events', iconColor: 'text-primary/80', action: 'achievement' },
    ],
  },
  {
    title: '系统偏好',
    items: [
      { label: '主题设置', icon: 'dark_mode', iconColor: 'text-secondary', value: 'Dark Mode', action: 'theme' },
      { label: '语言选择', icon: 'language', iconColor: 'text-secondary', value: '中文', action: 'language' },
      { label: '通知设置', icon: 'notifications', iconColor: 'text-secondary', action: 'reminders' },
    ],
  },
  {
    title: '其他',
    items: [
      { label: '意见反馈', icon: 'chat_bubble_outline', iconColor: 'text-tertiary', action: 'feedback' },
      { label: '关于我们', icon: 'info', iconColor: 'text-tertiary', action: 'about' },
      { label: '退出登录', icon: 'logout', iconColor: 'text-error', action: 'logout' },
    ],
  },
]
</script>

<style scoped>
@keyframes modal-in {
  from { opacity: 0; transform: scale(0.95); }
  to { opacity: 1; transform: scale(1); }
}
.animate-slide-up { animation: modal-in 0.2s ease-out; }
</style>
