import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { Reminder } from '@/types'
import { reminderApi } from '@/services/api'

export const useReminderStore = defineStore('reminders', () => {
  const reminders = ref<Reminder[]>([])
  const loading = ref(false)

  async function fetchReminders() {
    loading.value = true
    try {
      const res = await reminderApi.list()
      reminders.value = res.data
    } catch {
      // fallback mock data
      reminders.value = [
        { id: '1', title: '早起提醒', time: '07:00', repeat: 'daily', enabled: true },
        { id: '2', title: '今日三件事', time: '09:00', repeat: 'daily', enabled: true },
        { id: '3', title: '晚间复盘', time: '22:00', repeat: 'daily', enabled: false },
      ]
    } finally {
      loading.value = false
    }
  }

  async function createReminder(data: {
    title: string
    time: string
    repeat: string
    channel: string
  }) {
    const res = await reminderApi.create(data)
    reminders.value.unshift(res.data)
    return res.data
  }

  async function updateReminder(id: string, data: Partial<Reminder>) {
    const res = await reminderApi.update(id, data)
    const idx = reminders.value.findIndex(r => r.id === id)
    if (idx !== -1) reminders.value[idx] = { ...reminders.value[idx], ...res.data }
    return res.data
  }

  async function deleteReminder(id: string) {
    await reminderApi.delete(id)
    reminders.value = reminders.value.filter(r => r.id !== id)
  }

  async function toggleReminder(id: string) {
    const reminder = reminders.value.find(r => r.id === id)
    if (!reminder) return
    await updateReminder(id, { enabled: !reminder.enabled })
  }

  return { reminders, loading, fetchReminders, createReminder, updateReminder, deleteReminder, toggleReminder }
})
