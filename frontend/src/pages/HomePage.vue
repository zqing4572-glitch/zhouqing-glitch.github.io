<template>
  <div class="page-container px-6 max-w-lg mx-auto relative">
    <AppHeader title="节律执行助手" @settings="router.push('/settings')" />
    <div class="pt-8 pb-4">

      <!-- Day OS Status Banner -->
      <div class="rounded-3xl p-5 mb-6 border" :class="dayStatusConfig.bannerClass">
        <div class="flex items-center justify-between">
          <div class="flex items-center gap-3">
            <span class="material-symbols-outlined text-2xl" :style="{ fontVariationSettings: '\'FILL\' 1' }">
              {{ dayStatusConfig.icon }}
            </span>
            <div>
              <p class="font-label text-[10px] uppercase tracking-widest opacity-70">{{ dayStatusConfig.label }}</p>
              <p class="font-headline font-bold text-lg text-on-surface">{{ dayStatusConfig.message }}</p>
            </div>
          </div>
          <div class="text-right">
            <p class="text-2xl font-black font-headline">{{ currentTime }}</p>
            <p class="text-xs text-outline">{{ currentDate }}</p>
          </div>
        </div>
      </div>

      <!-- Greeting -->
      <div class="mb-6">
        <p class="font-label text-primary text-[10px] uppercase tracking-widest mb-2">节律执行助手 ASSISTANT</p>
        <h2 class="font-headline text-4xl font-extrabold tracking-tighter leading-tight text-on-surface">
          你好，<span class="text-secondary">{{ greetingName }}</span><br />让今日事竟成。
        </h2>
      </div>

      <!-- Today's Tasks -->
      <div class="mb-6">
        <div class="flex justify-between items-center mb-4">
          <h3 class="font-headline font-bold text-lg">今日三件事</h3>
          <div class="flex items-center gap-3">
            <button
              @click="handleGenerate"
              :disabled="generating"
              class="flex items-center gap-1 px-3 py-1.5 rounded-full bg-primary/10 border border-primary/20 text-primary text-[10px] font-bold uppercase tracking-wider hover:bg-primary/20 transition-colors"
            >
              <span v-if="generating" class="material-symbols-outlined text-sm animate-spin">progress_activity</span>
              <span v-else class="material-symbols-outlined text-sm" style="font-variation-settings:'FILL'1">auto_awesome</span>
              {{ generating ? '生成中...' : 'AI 生成' }}
            </button>
            <router-link to="/tasks" class="font-label text-[10px] text-primary uppercase tracking-widest">查看全部</router-link>
          </div>
        </div>
        <div class="space-y-3">
          <div
            v-for="task in todayTasks"
            :key="task.id"
            class="bg-surface-container-low rounded-2xl p-4 flex items-start gap-4"
            :class="task.type === 'required' ? 'border-l-4 border-error' : task.type === 'optional' ? 'border-l-4 border-tertiary' : 'border-l-4 border-outline'"
          >
            <div class="pt-1">
              <input
                type="checkbox"
                class="w-5 h-5 rounded-full border-2 border-outline-variant bg-transparent checked:bg-primary checked:border-primary cursor-pointer"
                :checked="task.status === 'done'"
                :disabled="completingId === task.id"
                @change="handleToggleTask(task)"
              />
            </div>
            <div class="flex-1">
              <div class="flex justify-between items-start mb-1">
                <h4 class="font-semibold text-on-surface">{{ task.title }}</h4>
                <span
                  v-if="task.source === 'ai'"
                  class="bg-primary/10 text-primary text-[10px] px-2 py-0.5 rounded uppercase font-bold"
                >AI</span>
              </div>
              <div class="flex items-center gap-3 text-outline text-xs">
                <span class="material-symbols-outlined text-sm">schedule</span>
                <span>{{ task.time }}</span>
                <span class="material-symbols-outlined text-sm" style="font-variation-settings:'FILL'1">stars</span>
                <span class="text-tertiary font-bold">+{{ task.pts }}</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Weekly Progress -->
      <div class="mb-6">
        <h3 class="font-headline font-bold text-lg mb-4">本周进度</h3>
        <div class="bg-surface-container-low rounded-3xl p-5">
          <div class="flex items-center justify-between mb-4">
            <div class="flex items-center gap-2">
              <span class="font-headline font-extrabold text-3xl text-primary">{{ weeklyProgress }}%</span>
              <div class="flex items-center gap-1 text-primary text-xs font-bold">
                <span class="material-symbols-outlined text-sm">trending_up</span>
                +{{ progressTrend }}%
              </div>
            </div>
            <span class="text-outline font-label text-[10px] uppercase tracking-widest">本周成就</span>
          </div>
          <div class="w-full h-2 bg-surface-container-highest rounded-full overflow-hidden">
            <div class="h-full bg-gradient-to-r from-cyan-500 to-purple-500 rounded-full" :style="`width: ${weeklyProgress}%`"></div>
          </div>
        </div>
      </div>

      <!-- Quick Actions -->
      <div>
        <h3 class="font-headline font-bold text-lg mb-4">快捷入口</h3>
        <div class="grid grid-cols-2 gap-3">
          <router-link
            v-for="action in quickActions"
            :key="action.path"
            :to="action.path"
            class="bg-surface-container-low rounded-2xl p-4 flex items-center gap-3 hover:bg-surface-container-high transition-colors"
          >
            <span class="material-symbols-outlined" :class="action.iconColor">{{ action.icon }}</span>
            <span class="font-semibold text-sm text-on-surface">{{ action.name }}</span>
          </router-link>
        </div>
      </div>
    </div>
    <BottomNav />
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import AppHeader from '@/components/AppHeader.vue'
import BottomNav from '@/components/BottomNav.vue'
import { useTaskStore } from '@/stores/tasks'
import { useAuthStore } from '@/stores/auth'
import { taskApi } from '@/services/api'
import { useToast } from '@/composables/useToast'

const router = useRouter()

const taskStore = useTaskStore()
const authStore = useAuthStore()
const toast = useToast()
const generating = ref(false)
const completingId = ref<string | null>(null)
const currentTime = ref('')
const currentDate = ref('')
let clockTimer: ReturnType<typeof setInterval> | null = null

function updateClock() {
  const now = new Date()
  const h = now.getHours()
  const m = String(now.getMinutes()).padStart(2, '0')
  currentTime.value = `${h}:${m}`
  const weekdays = ['周日', '周一', '周二', '周三', '周四', '周五', '周六']
  const wd = weekdays[now.getDay()]
  const mo = String(now.getMonth() + 1).padStart(2, '0')
  const d = String(now.getDate()).padStart(2, '0')
  currentDate.value = `${wd} ${mo}-${d}`
}

function getDayStatus(): 'normal' | 'gym' | 'overtime' | 'weekend' {
  const now = new Date()
  const day = now.getDay() // 0=Sun, 6=Sat
  const h = now.getHours()
  // 周六/周日 → 周末模式
  if (day === 0 || day === 6) return 'weekend'
  // 工作日 22:00 后 → 加班模式
  if (h >= 22) return 'overtime'
  // 工作日 06:00-08:00 → 健身模式
  if (h >= 6 && h < 8) return 'gym'
  return 'normal'
}

const dayStatusConfig = computed(() => {
  const status = getDayStatus()
  const configs = {
    normal: {
      label: '标准模式',
      icon: 'waving_hand',
      message: '专注今日，稳步前行',
      bannerClass: 'bg-surface-container-low border-white/5',
    },
    gym: {
      label: '健身模式',
      icon: 'fitness_center',
      message: '早起健身，开启活力一天',
      bannerClass: 'bg-green-500/10 border-green-500/20',
    },
    overtime: {
      label: '加班模式',
      icon: 'nightlight',
      message: '今日事今日毕，注意休息',
      bannerClass: 'bg-amber-500/10 border-amber-500/20',
    },
    weekend: {
      label: '周末模式',
      icon: 'weekend',
      message: '享受周末，充电再出发',
      bannerClass: 'bg-blue-500/10 border-blue-500/20',
    },
  }
  return configs[status]
})

onMounted(async () => {
  updateClock()
  clockTimer = setInterval(updateClock, 30000)
  await authStore.fetchMe()
  await taskStore.fetchTasks()
})

onUnmounted(() => {
  if (clockTimer) clearInterval(clockTimer)
})

const todayTasks = computed(() =>
  taskStore.tasks.filter(t => t.status === 'pending').slice(0, 3)
)

const greetingName = computed(() => authStore.user?.nickname || '朋友')

const weeklyProgress = computed(() => {
  const done = taskStore.tasks.filter(t => t.status === 'done').length
  const total = taskStore.tasks.length
  if (total === 0) return 0
  return Math.round((done / total) * 100)
})

const progressTrend = computed(() => {
  return Math.max(0, weeklyProgress.value - 66)
})

async function handleGenerate() {
  if (generating.value) return
  generating.value = true
  try {
    await taskApi.generateToday()
    await taskStore.fetchTasks()
  } catch {
    toast.error('AI 生成失败，请检查网络或后端服务')
  } finally {
    generating.value = false
  }
}

async function handleToggleTask(task: any) {
  if (completingId.value === task.id) return
  completingId.value = task.id
  try {
    if (task.status === 'done') {
      // uncomplete not implemented on backend; just revert visually
    } else {
      await taskStore.completeTask(task.id)
    }
  } finally {
    completingId.value = null
  }
}

const quickActions = [
  { name: '成长地图', path: '/growth', icon: 'map', iconColor: 'text-primary' },
  { name: '知识库', path: '/knowledge', icon: 'auto_stories', iconColor: 'text-secondary' },
  { name: '提醒中心', path: '/reminders', icon: 'notifications', iconColor: 'text-tertiary' },
  { name: '成就中心', path: '/achievement', icon: 'emoji_events', iconColor: 'text-primary' },
]
</script>
