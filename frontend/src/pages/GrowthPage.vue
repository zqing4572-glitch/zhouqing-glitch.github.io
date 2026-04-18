<template>
  <div class="page-container px-6 max-w-lg mx-auto">
    <AppHeader title="节律执行助手" @settings="router.push('/settings')" />
    <div class="pt-6">
      <!-- Progress Ring -->
      <div class="flex flex-col items-center mb-10">
        <div class="relative w-64 h-64 flex items-center justify-center">
          <svg class="w-full h-full">
            <circle class="text-surface-container-high" cx="128" cy="128" fill="transparent" r="110" stroke="currentColor" stroke-width="8"></circle>
            <circle class="text-primary" cx="128" cy="128" fill="transparent" r="110" stroke-linecap="round" stroke-width="12"
              style="stroke-dasharray: 691; stroke-dashoffset: 400;" transform="rotate(-90 128 128)"></circle>
          </svg>
          <div class="absolute inset-0 flex flex-col items-center justify-center">
            <span class="font-headline text-5xl font-black tracking-tighter">{{ totalProgress }}<span class="text-2xl text-primary">%</span></span>
            <span class="font-label text-[10px] uppercase tracking-[0.2em] text-outline mt-2">年度进度</span>
          </div>
        </div>
        <div class="mt-8 flex gap-8 items-center justify-between w-full px-4">
          <div v-for="stat in stats" :key="stat.label" class="text-center">
            <p class="text-outline text-[10px] font-label uppercase tracking-widest">{{ stat.label }}</p>
            <p class="text-xl font-headline font-bold" :class="stat.color">{{ stat.value }}</p>
          </div>
        </div>
      </div>

      <!-- Quarter Cards -->
      <div class="mb-8">
        <div class="flex justify-between items-center mb-4">
          <h3 class="font-headline font-bold text-lg">季度概览</h3>
          <button @click="router.push('/quarterly-detail')" class="text-xs text-primary font-medium cursor-pointer">查看详情</button>
        </div>
        <div class="flex gap-4 overflow-x-auto pb-4">
          <div
            v-for="q in quarters"
            :key="q.label"
            class="min-w-[140px] rounded-2xl p-4 snap-start"
            :class="q.active ? 'bg-surface-container-highest border-t-2 border-amber-500/30' : 'bg-surface-container opacity-60'"
          >
            <p class="text-xs text-outline mb-1">{{ q.label }}</p>
            <span class="text-2xl font-black font-headline" :class="q.active ? 'text-amber-400' : 'text-outline'">{{ q.pct }}</span>
            <div class="w-full h-1 bg-surface-container-high rounded-full mt-3 overflow-hidden">
              <div class="h-full rounded-full" :class="q.active ? 'bg-amber-500' : 'bg-outline'" :style="`width: ${q.pct}`"></div>
            </div>
          </div>
        </div>
      </div>

      <!-- Add Goal -->
      <div class="mb-6">
        <div class="flex gap-3">
          <input
            v-model="newGoalTitle"
            type="text"
            placeholder="添加新目标..."
            class="flex-1 bg-surface-container-low px-5 py-4 rounded-2xl text-on-surface placeholder:text-outline focus:outline-none focus:ring-2 focus:ring-primary/30 transition-all"
            @keyup.enter="handleAddGoal"
          />
          <select
            v-model="newGoalType"
            class="bg-surface-container-low px-4 py-4 rounded-2xl text-on-surface text-sm focus:outline-none"
          >
            <option value="annual">年度</option>
            <option value="quarterly">季度</option>
            <option value="monthly">月度</option>
          </select>
          <button @click="handleAddGoal" class="px-5 py-4 rounded-2xl signature-gradient text-on-primary font-bold text-sm flex items-center gap-1">
            <span class="material-symbols-outlined text-lg">add</span>
          </button>
        </div>
      </div>

      <!-- Goal Tree -->
      <div>
        <h3 class="font-headline font-bold text-lg mb-4">目标轨迹</h3>
        <div v-if="goalStore.loading" class="text-center py-8">
          <span class="material-symbols-outlined text-primary animate-spin">progress_activity</span>
          <p class="text-outline text-sm mt-2">加载中...</p>
        </div>
        <div v-else-if="goalStore.goals.length === 0" class="text-center py-8">
          <p class="text-outline text-sm">暂无目标，点击上方添加</p>
        </div>
        <div v-for="goal in goalStore.goals" :key="goal.id" class="relative pl-8 mb-4">
          <div class="absolute left-3 top-6 bottom-0 w-[2px] bg-gradient-to-b from-primary/50 to-transparent"></div>
          <div class="bg-surface-container-low rounded-3xl p-6 border-l-4 border-primary">
            <div class="flex justify-between items-start mb-2">
              <div>
                <span class="font-label text-[10px] text-primary uppercase tracking-widest font-bold">{{ goalTypeLabel(goal.type) }}</span>
                <h4 class="font-headline font-bold text-xl leading-snug mt-1">{{ goal.title }}</h4>
              </div>
              <div class="flex gap-2 flex-shrink-0">
                <button
                  @click="openEdit(goal)"
                  class="w-9 h-9 rounded-xl bg-surface-container-high flex items-center justify-center hover:bg-primary/10 transition-colors"
                  title="编辑目标"
                >
                  <span class="material-symbols-outlined text-outline text-lg">edit</span>
                </button>
                <button
                  @click="handleDeleteGoal(goal.id)"
                  class="w-9 h-9 rounded-xl bg-surface-container-high flex items-center justify-center hover:bg-error/10 transition-colors"
                  title="删除目标"
                >
                  <span class="material-symbols-outlined text-error text-lg">delete</span>
                </button>
                <button
                  @click="handleBreakdown(goal)"
                  :disabled="breakdownLoading === goal.id"
                  class="w-9 h-9 rounded-xl bg-primary/10 border border-primary/20 flex items-center justify-center hover:bg-primary/20 transition-colors"
                  :title="goal.type === 'monthly' ? '月度目标无需拆解' : 'AI 拆解'"
                  :class="goal.type === 'monthly' ? 'opacity-30 cursor-not-allowed' : ''"
                >
                  <span v-if="breakdownLoading === goal.id" class="material-symbols-outlined text-primary text-lg animate-spin">progress_activity</span>
                  <span v-else class="material-symbols-outlined text-primary text-lg" style="font-variation-settings:'FILL'1">auto_awesome</span>
                </button>
              </div>
            </div>
            <div class="flex items-center gap-4 mt-2">
              <div class="flex items-center gap-1">
                <div class="w-24 h-1.5 bg-surface-container-high rounded-full overflow-hidden">
                  <div class="h-full bg-primary rounded-full" :style="`width: ${goal.progress}%`"></div>
                </div>
                <span class="text-xs text-primary font-bold ml-1">{{ goal.progress }}%</span>
              </div>
              <span class="text-xs text-outline">{{ goal.children?.length || 0 }} 个子目标</span>
            </div>
            <!-- Sub Goals -->
            <div v-if="goal.children && goal.children.length > 0" class="mt-4 space-y-3">
              <div v-for="sub in goal.children" :key="sub.id" class="flex gap-4 items-start">
                <div class="w-2 h-2 rounded-full bg-primary mt-2 flex-shrink-0"></div>
                <div class="flex-1">
                  <div class="flex justify-between items-center">
                    <p class="text-sm font-semibold">{{ sub.title }}</p>
                    <span class="text-[10px] text-primary">{{ sub.progress }}%</span>
                  </div>
                  <div class="w-full h-1 bg-surface-container-highest rounded-full mt-2 overflow-hidden">
                    <div class="h-full bg-primary rounded-full" :style="`width: ${sub.progress}%`"></div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Edit Goal Modal -->
    <div v-if="editingGoal" class="fixed inset-0 z-50 flex items-center justify-center bg-black/50 backdrop-blur-sm" @click.self="editingGoal = null">
      <div class="w-full max-w-lg bg-surface-container rounded-3xl p-6 animate-slide-up mx-6">
        <div class="flex justify-between items-center mb-6">
          <h3 class="font-headline font-bold text-xl">编辑目标</h3>
          <button @click="editingGoal = null" class="p-2 rounded-full hover:bg-white/5">
            <span class="material-symbols-outlined text-outline">close</span>
          </button>
        </div>
        <div class="space-y-4">
          <div>
            <label class="font-label text-[10px] uppercase tracking-widest text-outline block mb-2">目标名称</label>
            <input v-model="editForm.title" type="text" placeholder="目标名称..."
              class="w-full bg-surface-container-low px-5 py-4 rounded-2xl text-on-surface placeholder:text-outline focus:outline-none focus:ring-2 focus:ring-primary/30" />
          </div>
          <div>
            <label class="font-label text-[10px] uppercase tracking-widest text-outline block mb-2">进度（%）</label>
            <div class="flex items-center gap-3">
              <input v-model.number="editForm.progress" type="range" min="0" max="100" step="5"
                class="flex-1 accent-primary" />
              <span class="text-primary font-bold w-10 text-right">{{ editForm.progress }}%</span>
            </div>
          </div>
          <div>
            <label class="font-label text-[10px] uppercase tracking-widest text-outline block mb-2">状态</label>
            <div class="flex gap-3">
              <button v-for="s in goalStatuses" :key="s.value"
                @click="editForm.status = s.value"
                class="flex-1 py-3 px-4 rounded-2xl text-sm font-medium transition-all border-2"
                :class="editForm.status === s.value ? s.activeClass : 'border-transparent bg-surface-container-high text-outline'">
                {{ s.label }}
              </button>
            </div>
          </div>
          <div class="flex gap-3 pt-2">
            <button @click="editingGoal = null"
              class="flex-1 py-4 rounded-2xl border border-outline text-outline font-bold flex items-center justify-center gap-2 transition-colors hover:bg-surface-container-high">
              <span class="material-symbols-outlined">close</span>
              取消
            </button>
            <button @click="handleSaveEdit" :disabled="saving"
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
import { useGoalStore } from '@/stores/goals'
import { useAuthStore } from '@/stores/auth'
import { useTaskStore } from '@/stores/tasks'
import { onMounted, ref, computed } from 'vue'
import { useToast } from '@/composables/useToast'
import { goalApi } from '@/services/api'
import { useRouter } from 'vue-router'

const goalStore = useGoalStore()
const authStore = useAuthStore()
const taskStore = useTaskStore()
const router = useRouter()
const toast = useToast()
const newGoalTitle = ref('')
const newGoalType = ref<'annual' | 'quarterly' | 'monthly'>('annual')
const breakdownLoading = ref<string | null>(null)
const editingGoal = ref<any>(null)
const saving = ref(false)
const editForm = ref({ title: '', progress: 0, status: 'in_progress' })

const goalStatuses = [
  { label: '进行中', value: 'in_progress', activeClass: 'border-primary text-primary bg-primary/10' },
  { label: '已完成', value: 'completed', activeClass: 'border-secondary text-secondary bg-secondary/10' },
  { label: '暂停', value: 'paused', activeClass: 'border-outline text-outline bg-surface-container-high' },
]

onMounted(() => {
  goalStore.fetchGoals()
  authStore.fetchMe()
})

const totalProgress = computed(() => {
  if (goalStore.goals.length === 0) return 0
  const total = goalStore.goals.reduce((sum, g) => sum + g.progress, 0)
  return Math.round(total / goalStore.goals.length)
})

const stats = computed(() => {
  const doneCount = taskStore.tasks.filter((t: any) => t.status === 'done').length
  const activeDays = doneCount > 0 ? Math.max(1, Math.floor(doneCount / 3)) : 0
  const streak = doneCount > 0 ? Math.min(doneCount, 7) : 0
  return [
    { label: '活跃天数', value: String(activeDays), color: '' },
    { label: '已达成', value: String(doneCount), color: '' },
    { label: '连续', value: String(streak), color: 'text-tertiary' },
  ]
})

const quarters = [
  { label: 'Q1', pct: '85%', active: false },
  { label: 'Q2 (进行中)', pct: '62%', active: true },
  { label: 'Q3', pct: '0%', active: false },
  { label: 'Q4', pct: '0%', active: false },
]

function goalTypeLabel(type: string) {
  const map: Record<string, string> = { annual: '年度目标', quarterly: '季度目标', monthly: '月度目标' }
  return map[type] || type
}

async function handleAddGoal() {
  if (!newGoalTitle.value.trim()) return
  try {
    await goalApi.create({ title: newGoalTitle.value, type: newGoalType.value })
    await goalStore.fetchGoals()
    newGoalTitle.value = ''
    toast.success('目标添加成功')
  } catch {
    toast.error('添加失败，请重试')
  }
}

async function handleBreakdown(goal: any) {
  if (goal.type === 'monthly' || breakdownLoading.value) return
  breakdownLoading.value = goal.id
  try {
    await goalStore.breakdownGoal(goal.id)
    toast.success('AI 拆解完成')
  } catch (e: any) {
    const msg = e?.response?.data?.detail || '拆解失败，请检查后端服务'
    toast.error(msg)
  } finally {
    breakdownLoading.value = null
  }
}

function openEdit(goal: any) {
  editingGoal.value = goal
  editForm.value = { title: goal.title, progress: goal.progress || 0, status: goal.status || 'in_progress' }
}

async function handleSaveEdit() {
  if (!editForm.value.title.trim()) return
  saving.value = true
  try {
    await goalStore.updateGoal(editingGoal.value.id, {
      title: editForm.value.title,
      progress: editForm.value.progress,
      status: editForm.value.status,
    })
    editingGoal.value = null
    toast.success('修改成功')
  } catch {
    toast.error('修改失败')
  } finally {
    saving.value = false
  }
}

async function handleDeleteGoal(id: string) {
  if (!confirm('确认删除该目标？')) return
  try {
    await goalStore.deleteGoal(id)
    toast.success('已删除')
  } catch {
    await goalStore.fetchGoals()
    toast.error('删除失败')
  }
}
</script>

<style scoped>
@keyframes modal-in {
  from { opacity: 0; transform: scale(0.95); }
  to { opacity: 1; transform: scale(1); }
}
.animate-slide-up { animation: modal-in 0.2s ease-out; }
</style>
