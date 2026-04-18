import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import type { Task } from '@/types'
import { taskApi } from '@/services/api'

export const useTaskStore = defineStore('tasks', () => {
  const tasks = ref<Task[]>([])
  const loading = ref(false)

  async function fetchTasks(status?: string) {
    loading.value = true
    try {
      const res = await taskApi.list(status)
      tasks.value = res.data
    } catch {
      // fallback to mock
      tasks.value = [
        {
          id: '1',
          title: '完成Q4项目汇报PPT初稿',
          type: 'required',
          status: 'pending',
          dueTime: '14:30 - 15:30',
          pts: 50,
          source: 'ai',
        },
        {
          id: '2',
          title: '预订下周上海出差酒店',
          type: 'optional',
          status: 'pending',
          dueTime: '17:00 前',
          pts: 20,
          source: 'manual',
        },
        {
          id: '3',
          title: '确认早晨会议纪要',
          type: 'required',
          status: 'done',
          completedAt: '09:15',
          pts: 10,
          source: 'manual',
        },
      ]
    } finally {
      loading.value = false
    }
  }

  async function createTask(data: any) {
    const res = await taskApi.create(data)
    tasks.value.unshift(res.data)
    return res.data
  }

  async function completeTask(id: string) {
    const res = await taskApi.complete(id)
    const idx = tasks.value.findIndex(t => t.id === id)
    if (idx !== -1) tasks.value[idx] = res.data
    return res.data
  }

  async function rescheduleTask(id: string) {
    const res = await taskApi.reschedule(id)
    const idx = tasks.value.findIndex(t => t.id === id)
    if (idx !== -1) tasks.value[idx] = res.data
    return res.data
  }

  async function updateTask(id: string, data: any) {
    const res = await taskApi.update(id, data)
    const idx = tasks.value.findIndex(t => t.id === id)
    if (idx !== -1) tasks.value[idx] = res.data
    return res.data
  }

  async function deleteTask(id: string) {
    await taskApi.delete(id)
    tasks.value = tasks.value.filter(t => t.id !== id)
  }

  const overdueCount = computed(() => tasks.value.filter(t => t.status === 'overdue').length)

  return {
    tasks,
    loading,
    overdueCount,
    fetchTasks,
    createTask,
    completeTask,
    rescheduleTask,
    updateTask,
    deleteTask,
  }
})
