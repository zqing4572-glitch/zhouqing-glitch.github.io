<template>
  <div class="page-container px-6 max-w-lg mx-auto">
    <AppHeader title="提醒中心" @settings="router.push('/settings')" />
    <div class="pt-6 space-y-6">

      <!-- Channel Status -->
      <div class="bg-surface-container-low rounded-3xl p-5">
        <h3 class="font-headline font-bold text-lg mb-4">通知渠道</h3>
        <div class="flex gap-3">
          <div
            v-for="ch in channels"
            :key="ch.value"
            class="flex-1 flex flex-col items-center gap-2 p-4 rounded-2xl cursor-pointer transition-all border-2"
            :class="activeChannel === ch.value
              ? `${ch.borderColor} ${ch.bgColor}`
              : 'border-transparent bg-surface-container-high hover:bg-surface-container-highest'"
            @click="activeChannel = ch.value"
          >
            <span class="material-symbols-outlined text-2xl" :class="ch.iconColor">{{ ch.icon }}</span>
            <span class="text-xs font-bold" :class="activeChannel === ch.value ? ch.textColor : 'text-outline'">{{ ch.label }}</span>
          </div>
        </div>
      </div>

      <!-- Loading -->
      <div v-if="reminderStore.loading" class="text-center py-8">
        <span class="material-symbols-outlined text-primary animate-spin">progress_activity</span>
      </div>

      <!-- Reminder List -->
      <div v-else class="space-y-3">
        <div class="flex justify-between items-center mb-2">
          <h3 class="font-headline font-bold text-lg">提醒列表</h3>
          <button
            @click="openAddModal()"
            class="flex items-center gap-1 px-3 py-1.5 rounded-full bg-primary/10 border border-primary/20 text-primary text-[10px] font-bold uppercase tracking-wider hover:bg-primary/20 transition-colors"
          >
            <span class="material-symbols-outlined text-sm">add</span>
            新增
          </button>
        </div>

        <!-- Empty -->
        <div v-if="reminderStore.reminders.length === 0" class="text-center py-12">
          <span class="material-symbols-outlined text-outline text-4xl mb-3">notifications_off</span>
          <p class="text-outline text-sm">暂无提醒，点击上方添加</p>
        </div>

        <!-- Cards -->
        <div
          v-for="reminder in reminderStore.reminders"
          :key="reminder.id"
          class="bg-surface-container-low rounded-2xl p-5"
        >
          <div class="flex items-start justify-between">
            <div class="flex items-start gap-3">
              <!-- Channel Icon -->
              <div class="w-10 h-10 rounded-xl flex items-center justify-center mt-0.5"
                :class="getChannelBg(reminder.channel || 'in_app')">
                <span class="material-symbols-outlined text-lg"
                  :class="getChannelIconColor(reminder.channel || 'in_app')">
                  {{ getChannelIcon(reminder.channel || 'in_app') }}
                </span>
              </div>
              <div>
                <h4 class="font-bold text-on-surface">{{ reminder.title }}</h4>
                <p class="text-primary font-bold text-lg mt-1">{{ reminder.time }}</p>
                <div class="flex items-center gap-2 mt-2">
                  <span class="text-xs text-outline px-2 py-0.5 bg-surface-container-high rounded-full">
                    {{ getRepeatLabel(reminder.repeat) }}
                  </span>
                  <span class="text-xs px-2 py-0.5 rounded-full"
                    :class="reminder.enabled
                      ? 'bg-green-500/10 text-green-400'
                      : 'bg-surface-container-high text-outline'">
                    {{ reminder.enabled ? '已开启' : '已关闭' }}
                  </span>
                </div>
              </div>
            </div>

            <div class="flex items-center gap-2">
              <!-- Toggle -->
              <button
                @click="handleToggle(reminder.id)"
                class="relative w-11 h-6 rounded-full transition-colors"
                :class="reminder.enabled ? 'bg-primary' : 'bg-surface-container-high'"
              >
                <span class="absolute top-1 w-4 h-4 rounded-full bg-white shadow transition-all"
                  :class="reminder.enabled ? 'left-6' : 'left-1'"></span>
              </button>

              <!-- Edit -->
              <button
                @click="openEdit(reminder)"
                class="w-9 h-9 rounded-xl bg-surface-container-high flex items-center justify-center hover:bg-primary/10 transition-colors"
                title="编辑"
              >
                <span class="material-symbols-outlined text-outline text-lg">edit</span>
              </button>

              <!-- Delete -->
              <button
                @click="handleDelete(reminder.id)"
                class="w-9 h-9 rounded-xl bg-surface-container-high flex items-center justify-center hover:bg-error/10 transition-colors"
                title="删除"
              >
                <span class="material-symbols-outlined text-error text-lg">delete</span>
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Add/Edit Modal -->
    <div
      v-if="showModal"
      class="fixed inset-0 z-50 flex items-center justify-center bg-black/50 backdrop-blur-sm"
      @click.self="closeModal"
    >
      <div class="w-full max-w-lg bg-surface-container rounded-3xl p-6 animate-slide-up mx-6">
        <div class="flex justify-between items-center mb-6">
          <h3 class="font-headline font-bold text-xl">{{ editingReminder ? '编辑提醒' : '新增提醒' }}</h3>
          <button @click="closeModal" class="p-2 rounded-full hover:bg-white/5">
            <span class="material-symbols-outlined text-outline">close</span>
          </button>
        </div>

        <div class="space-y-5">
          <!-- Title -->
          <div>
            <label class="font-label text-[10px] uppercase tracking-widest text-outline block mb-2">提醒名称</label>
            <input
              v-model="form.title"
              type="text"
              placeholder="例如：早起提醒"
              class="w-full bg-surface-container-low px-5 py-4 rounded-2xl text-on-surface placeholder:text-outline focus:outline-none focus:ring-2 focus:ring-primary/30"
            />
          </div>

          <!-- Time -->
          <div>
            <label class="font-label text-[10px] uppercase tracking-widest text-outline block mb-2">提醒时间</label>
            <input
              v-model="form.time"
              type="time"
              class="w-full bg-surface-container-low px-5 py-4 rounded-2xl text-on-surface focus:outline-none focus:ring-2 focus:ring-primary/30"
            />
          </div>

          <!-- Repeat -->
          <div>
            <label class="font-label text-[10px] uppercase tracking-widest text-outline block mb-2">重复频率</label>
            <div class="flex gap-2">
              <button
                v-for="r in repeatOptions"
                :key="r.value"
                @click="form.repeat = r.value"
                class="flex-1 py-3 px-4 rounded-2xl text-sm font-medium transition-all border-2"
                :class="form.repeat === r.value
                  ? 'border-primary text-primary bg-primary/10'
                  : 'border-transparent bg-surface-container-high text-outline'"
              >
                {{ r.label }}
              </button>
            </div>
          </div>

          <!-- Channel -->
          <div>
            <label class="font-label text-[10px] uppercase tracking-widest text-outline block mb-2">通知渠道</label>
            <div class="flex gap-2">
              <button
                v-for="ch in channels"
                :key="ch.value"
                @click="form.channel = ch.value"
                class="flex-1 flex items-center justify-center gap-2 py-3 px-4 rounded-2xl text-sm font-medium transition-all border-2"
                :class="form.channel === ch.value
                  ? `${ch.borderColor} ${ch.bgColor}`
                  : 'border-transparent bg-surface-container-high text-outline'"
              >
                <span class="material-symbols-outlined text-base">{{ ch.icon }}</span>
                {{ ch.label }}
              </button>
            </div>
          </div>

          <!-- Actions -->
          <div class="flex gap-3 pt-2">
            <button
              @click="closeModal"
              class="flex-1 py-4 rounded-2xl border border-outline text-outline font-bold flex items-center justify-center gap-2 transition-colors hover:bg-surface-container-high"
            >
              <span class="material-symbols-outlined">close</span>
              取消
            </button>
            <button
              @click="handleSave"
              :disabled="!form.title.trim() || !form.time || saving"
              class="flex-1 py-4 signature-gradient rounded-2xl text-on-primary font-bold flex items-center justify-center gap-2 active:scale-95 transition-transform disabled:opacity-40"
            >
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
import { useReminderStore } from '@/stores/reminders'
import { useToast } from '@/composables/useToast'
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const reminderStore = useReminderStore()
const toast = useToast()
const showModal = ref(false)
const editingReminder = ref<any>(null)
const saving = ref(false)
const activeChannel = ref('in_app')

const form = ref({
  title: '',
  time: '09:00',
  repeat: 'daily',
  channel: 'in_app',
})

const repeatOptions = [
  { label: '仅一次', value: 'once' },
  { label: '每天', value: 'daily' },
  { label: '每周', value: 'weekly' },
]

const channels = [
  { label: '站内', value: 'in_app', icon: 'notifications', iconColor: 'text-primary', borderColor: 'border-primary', bgColor: 'bg-primary/10', textColor: 'text-primary' },
  { label: '企微', value: 'wecom', icon: 'group', iconColor: 'text-green-400', borderColor: 'border-green-500', bgColor: 'bg-green-500/10', textColor: 'text-green-400' },
  { label: '飞书', value: 'feishu', icon: 'mail', iconColor: 'text-blue-400', borderColor: 'border-blue-500', bgColor: 'bg-blue-500/10', textColor: 'text-blue-400' },
  { label: '钉钉', value: 'dingtalk', icon: 'chat', iconColor: 'text-orange-400', borderColor: 'border-orange-500', bgColor: 'bg-orange-500/10', textColor: 'text-orange-400' },
]

onMounted(() => {
  reminderStore.fetchReminders()
})

function getRepeatLabel(repeat: string) {
  const map: Record<string, string> = { once: '仅一次', daily: '每天', weekly: '每周' }
  return map[repeat] || repeat
}

function getChannelIcon(channel: string) {
  const map: Record<string, string> = {
    in_app: 'notifications',
    wecom: 'group',
    feishu: 'mail',
    dingtalk: 'chat',
  }
  return map[channel] || 'notifications'
}

function getChannelIconColor(channel: string) {
  const map: Record<string, string> = {
    in_app: 'text-primary',
    wecom: 'text-green-400',
    feishu: 'text-blue-400',
    dingtalk: 'text-orange-400',
  }
  return map[channel] || 'text-outline'
}

function getChannelBg(channel: string) {
  const map: Record<string, string> = {
    in_app: 'bg-primary/10',
    wecom: 'bg-green-500/10',
    feishu: 'bg-blue-500/10',
    dingtalk: 'bg-orange-500/10',
  }
  return map[channel] || 'bg-surface-container-high'
}

function openAddModal() {
  editingReminder.value = null
  form.value = { title: '', time: '09:00', repeat: 'daily', channel: 'in_app' }
  showModal.value = true
}

function openEdit(reminder: any) {
  editingReminder.value = reminder
  form.value = {
    title: reminder.title,
    time: reminder.time,
    repeat: reminder.repeat,
    channel: reminder.channel,
  }
  showModal.value = true
}

function closeModal() {
  showModal.value = false
  editingReminder.value = null
  saving.value = false
}

async function handleSave() {
  if (!form.value.title.trim() || !form.value.time) return
  saving.value = true
  try {
    if (editingReminder.value) {
      await reminderStore.updateReminder(editingReminder.value.id, {
        title: form.value.title,
        time: form.value.time,
        repeat: form.value.repeat,
        channel: form.value.channel,
      })
      toast.success('修改成功')
    } else {
      await reminderStore.createReminder({
        title: form.value.title,
        time: form.value.time,
        repeat: form.value.repeat,
        channel: form.value.channel,
      })
      toast.success('提醒创建成功')
    }
    closeModal()
  } catch (e: any) {
    const msg = e?.response?.data?.detail || '操作失败'
    toast.error(msg)
  } finally {
    saving.value = false
  }
}

async function handleToggle(id: string) {
  try {
    await reminderStore.toggleReminder(id)
  } catch {
    toast.error('操作失败')
  }
}

async function handleDelete(id: string) {
  if (!confirm('确认删除该提醒？')) return
  try {
    await reminderStore.deleteReminder(id)
    toast.success('已删除')
  } catch {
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
