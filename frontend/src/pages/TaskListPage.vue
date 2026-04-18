<template>
  <div class="page-container px-6 max-w-lg mx-auto">
    <AppHeader title="节律执行助手" @settings="router.push('/settings')" />
    <div class="pt-6">
      <h2 class="font-headline text-4xl font-extrabold tracking-tighter mb-8">
        你好，<span class="text-secondary">专注</span><br />让今日事竟成。
      </h2>

      <!-- Tabs -->
      <div class="flex items-center gap-6 mb-8 overflow-x-auto">
        <button
          v-for="tab in tabs"
          :key="tab.value"
          @click="activeTab = tab.value; fetchFiltered()"
          class="font-headline font-bold whitespace-nowrap transition-all"
          :class="activeTab === tab.value ? 'text-primary' : 'text-outline hover:text-cyan-400'"
        >
          {{ tab.label }}
          <span v-if="tab.value === 'overdue' && taskStore.overdueCount > 0"
            class="bg-error text-on-error text-[10px] px-1.5 py-0.5 rounded-full font-bold ml-1">
            {{ taskStore.overdueCount }}
          </span>
        </button>
      </div>

      <!-- Loading -->
      <div v-if="taskStore.loading" class="text-center py-8">
        <span class="material-symbols-outlined text-primary animate-spin">progress_activity</span>
      </div>

      <!-- Task List -->
      <div v-else class="space-y-4">
        <div
          v-for="task in filteredTasks"
          :key="task.id"
          class="bg-surface-container-low rounded-2xl p-5 flex items-start gap-4"
          :class="[getBorderClass(task.type), task.status === 'done' ? 'opacity-60' : '']"
        >
          <div class="pt-1">
            <input
              type="checkbox"
              :checked="task.status === 'done'"
              @change="handleComplete(task)"
              class="w-6 h-6 rounded-full border-2 border-outline-variant bg-transparent checked:bg-primary checked:border-primary cursor-pointer"
            />
          </div>
          <div class="flex-1">
            <div class="flex justify-between items-start mb-2">
              <h3 class="font-headline font-bold text-lg" :class="task.status === 'done' ? 'line-through' : ''">
                {{ task.title }}
              </h3>
              <div class="flex gap-2">
                <span v-if="task.source === 'ai'" class="bg-primary/10 text-primary text-[10px] px-2 py-0.5 rounded uppercase font-bold">AI</span>
                <span v-if="task.type === 'fallback'" class="bg-tertiary/10 text-tertiary text-[10px] px-2 py-0.5 rounded uppercase font-bold">清债</span>
              </div>
            </div>
            <div class="flex items-center gap-3 text-outline text-xs">
              <span class="material-symbols-outlined text-sm">schedule</span>
              <span>{{ task.dueTime || '全天' }}</span>
              <span class="material-symbols-outlined text-sm" style="font-variation-settings:'FILL'1">stars</span>
              <span class="text-tertiary font-bold">+{{ task.pts }}</span>
              <button
                v-if="task.status !== 'done'"
                @click="openEdit(task)"
                class="ml-2 text-outline hover:text-primary transition-colors"
                title="编辑"
              >
                <span class="material-symbols-outlined text-sm">edit</span>
              </button>
              <button
                v-if="task.status !== 'done'"
                @click="handleReschedule(task)"
                class="text-outline hover:text-primary transition-colors"
                title="延期"
              >
                <span class="material-symbols-outlined text-sm">more_time</span>
              </button>
              <button
                @click="handleDelete(task.id)"
                class="text-outline hover:text-error transition-colors"
                title="删除"
              >
                <span class="material-symbols-outlined text-sm">delete</span>
              </button>
            </div>
            <div v-if="(task.rescheduleCount ?? task.reschedule_count ?? 0) > 0" class="text-[10px] text-tertiary mt-1">
              已延期 {{ task.rescheduleCount ?? task.reschedule_count ?? 0 }} 次
              <span v-if="task.type === 'fallback'" class="text-error">(已降级保底)</span>
            </div>
          </div>
        </div>

        <!-- Empty State -->
        <div v-if="filteredTasks.length === 0 && !taskStore.loading" class="text-center py-12">
          <span class="material-symbols-outlined text-outline text-4xl mb-3">task_alt</span>
          <p class="text-outline text-sm">暂无任务</p>
        </div>
      </div>

      <!-- Add Task FAB -->
      <button
        @click="showAddModal = true"
        class="fixed right-6 bottom-24 w-14 h-14 rounded-full signature-gradient shadow-lg flex items-center justify-center ambient-glow active:scale-95 transition-transform z-40"
      >
        <span class="material-symbols-outlined text-on-primary" style="font-variation-settings:'FILL'1">add</span>
      </button>
    </div>

    <!-- Add Task Modal -->
    <div v-if="showAddModal" class="fixed inset-0 z-50 flex items-center justify-center bg-black/50 backdrop-blur-sm" @click.self="showAddModal = false">
      <div class="w-full max-w-lg bg-surface-container rounded-3xl p-6 animate-slide-up mx-6">
        <div class="flex justify-between items-center mb-6">
          <h3 class="font-headline font-bold text-xl">新建任务</h3>
          <button @click="showAddModal = false" class="p-2 rounded-full hover:bg-white/5">
            <span class="material-symbols-outlined text-outline">close</span>
          </button>
        </div>
        <div class="space-y-4">
          <div>
            <label class="font-label text-[10px] uppercase tracking-widest text-outline block mb-2">任务名称</label>
            <input v-model="newTask.title" type="text" placeholder="输入任务内容..."
              class="w-full bg-surface-container-low px-5 py-4 rounded-2xl text-on-surface placeholder:text-outline focus:outline-none focus:ring-2 focus:ring-primary/30" />
          </div>
          <div>
            <label class="font-label text-[10px] uppercase tracking-widest text-outline block mb-2">类型</label>
            <div class="flex gap-3">
              <button v-for="t in taskTypes" :key="t.value"
                @click="newTask.type = t.value"
                class="flex-1 py-3 px-4 rounded-2xl text-sm font-medium transition-all"
                :class="newTask.type === t.value ? `border-2 ${t.color}` : 'bg-surface-container-high text-outline'">
                {{ t.label }}
              </button>
            </div>
          </div>
          <div class="flex gap-3 pt-2">
            <button @click="showAddModal = false"
              class="flex-1 py-4 rounded-2xl border border-outline text-outline font-bold flex items-center justify-center gap-2 transition-colors hover:bg-surface-container-high">
              <span class="material-symbols-outlined">close</span>
              取消
            </button>
            <button @click="handleCreate" :disabled="!newTask.title.trim()"
              class="flex-1 py-4 signature-gradient rounded-2xl text-on-primary font-bold flex items-center justify-center gap-2 active:scale-95 transition-transform disabled:opacity-40">
              <span class="material-symbols-outlined">check</span>
              确认
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Edit Task Modal -->
    <div v-if="editingTask" class="fixed inset-0 z-50 flex items-center justify-center bg-black/50 backdrop-blur-sm" @click.self="editingTask = null">
      <div class="w-full max-w-lg bg-surface-container rounded-3xl p-6 animate-slide-up mx-6">
        <div class="flex justify-between items-center mb-6">
          <h3 class="font-headline font-bold text-xl">编辑任务</h3>
          <button @click="editingTask = null" class="p-2 rounded-full hover:bg-white/5">
            <span class="material-symbols-outlined text-outline">close</span>
          </button>
        </div>
        <div class="space-y-4">
          <div>
            <label class="font-label text-[10px] uppercase tracking-widest text-outline block mb-2">任务名称</label>
            <input v-model="editForm.title" type="text" placeholder="输入任务内容..."
              class="w-full bg-surface-container-low px-5 py-4 rounded-2xl text-on-surface placeholder:text-outline focus:outline-none focus:ring-2 focus:ring-primary/30" />
          </div>
          <div>
            <label class="font-label text-[10px] uppercase tracking-widest text-outline block mb-2">类型</label>
            <div class="flex gap-3">
              <button v-for="t in taskTypes" :key="t.value"
                @click="editForm.type = t.value"
                class="flex-1 py-3 px-4 rounded-2xl text-sm font-medium transition-all border-2"
                :class="editForm.type === t.value ? t.color : 'border-transparent bg-surface-container-high text-outline'">
                {{ t.label }}
              </button>
            </div>
          </div>
          <div>
            <label class="font-label text-[10px] uppercase tracking-widest text-outline block mb-2">截止时间</label>
            <div class="flex gap-2 flex-wrap">
              <button v-for="t in timeOptions" :key="t.value"
                @click="editForm.dueTime = t.value"
                class="py-2 px-4 rounded-xl text-sm font-medium transition-all border-2"
                :class="editForm.dueTime === t.value ? 'border-primary text-primary bg-primary/10' : 'border-transparent bg-surface-container-high text-outline'">
                {{ t.label }}
              </button>
            </div>
          </div>
          <div class="flex gap-3 pt-2">
            <button @click="editingTask = null"
              class="flex-1 py-4 rounded-2xl border border-outline text-outline font-bold flex items-center justify-center gap-2 transition-colors hover:bg-surface-container-high">
              <span class="material-symbols-outlined">close</span>
              取消
            </button>
            <button @click="handleSaveEdit" :disabled="!editForm.title.trim() || saving"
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
import { useRouter } from 'vue-router'
import { ref, computed, onMounted } from 'vue'
import AppHeader from '@/components/AppHeader.vue'
import BottomNav from '@/components/BottomNav.vue'
import { useTaskStore } from '@/stores/tasks'
import { useToast } from '@/composables/useToast'

const router = useRouter()

const taskStore = useTaskStore()
const toast = useToast()
const activeTab = ref('all')
const showAddModal = ref(false)
const editingTask = ref<any>(null)
const saving = ref(false)
const newTask = ref({ title: '', type: 'optional' })
const editForm = ref({ title: '', type: 'optional', dueTime: '' })
const actionLoading = ref<string | null>(null)

const tabs = [
  { label: '全部', value: 'all' },
  { label: '待办', value: 'pending' },
  { label: '已完成', value: 'done' },
  { label: '逾期', value: 'overdue' },
]

const taskTypes = [
  { label: '必做', value: 'required', color: 'border-error text-error bg-error/10' },
  { label: '可做', value: 'optional', color: 'border-tertiary text-tertiary bg-tertiary/10' },
  { label: '保底', value: 'fallback', color: 'border-outline text-outline bg-surface-container-high' },
]

const timeOptions = [
  { label: '全天', value: '全天' },
  { label: '09:00', value: '09:00' },
  { label: '10:00', value: '10:00' },
  { label: '11:00', value: '11:00' },
  { label: '12:00', value: '12:00' },
  { label: '13:00', value: '13:00' },
  { label: '14:00', value: '14:00' },
  { label: '15:00', value: '15:00' },
  { label: '16:00', value: '16:00' },
  { label: '17:00', value: '17:00' },
  { label: '18:00', value: '18:00' },
  { label: '19:00', value: '19:00' },
  { label: '20:00', value: '20:00' },
  { label: '21:00', value: '21:00' },
  { label: '22:00', value: '22:00' },
  { label: '23:00', value: '23:00' },
  { label: '24:00', value: '24:00' },
]

onMounted(() => {
  taskStore.fetchTasks()
})

const filteredTasks = computed(() => {
  if (activeTab.value === 'all') return taskStore.tasks
  return taskStore.tasks.filter(t => t.status === activeTab.value)
})

function getBorderClass(type: string) {
  if (type === 'required') return 'border-l-4 border-error'
  if (type === 'optional') return 'border-l-4 border-tertiary'
  return 'border-l-4 border-outline'
}

async function handleComplete(task: any) {
  if (actionLoading.value === task.id) return
  actionLoading.value = task.id
  try {
    await taskStore.completeTask(task.id)
    toast.success('任务完成！')
  } catch {
    toast.error('操作失败')
  } finally {
    actionLoading.value = null
  }
}

async function handleReschedule(task: any) {
  if (actionLoading.value === task.id) return
  actionLoading.value = task.id
  try {
    await taskStore.rescheduleTask(task.id)
    toast.success('已延期一天')
  } catch {
    toast.error('操作失败')
  } finally {
    actionLoading.value = null
  }
}

async function handleDelete(id: string) {
  if (!confirm('确认删除该任务？')) return
  try {
    await taskStore.deleteTask(id)
    toast.success('已删除')
  } catch {
    toast.error('删除失败')
  }
}

async function handleCreate() {
  if (!newTask.value.title.trim()) return
  try {
    await taskStore.createTask({ title: newTask.value.title, type: newTask.value.type })
    newTask.value = { title: '', type: 'optional' }
    showAddModal.value = false
    toast.success('任务创建成功')
  } catch {
    toast.error('创建失败')
  }
}

function openEdit(task: any) {
  editingTask.value = task
  editForm.value = { title: task.title, type: task.type || 'optional', dueTime: task.dueTime || '' }
}

async function handleSaveEdit() {
  if (!editForm.value.title.trim() || saving.value) return
  saving.value = true
  try {
    await taskStore.updateTask(editingTask.value.id, {
      title: editForm.value.title,
      type: editForm.value.type,
      dueTime: editForm.value.dueTime || null,
    })
    editingTask.value = null
    toast.success('修改成功')
  } catch {
    toast.error('修改失败')
  } finally {
    saving.value = false
  }
}

async function fetchFiltered() {
  const status = activeTab.value === 'all' ? undefined : activeTab.value
  await taskStore.fetchTasks(status)
}
</script>

<style scoped>
@keyframes modal-in {
  from { opacity: 0; transform: scale(0.95); }
  to { opacity: 1; transform: scale(1); }
}
.animate-slide-up { animation: modal-in 0.2s ease-out; }
</style>
