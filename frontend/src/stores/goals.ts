import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { Goal } from '@/types'
import { goalApi } from '@/services/api'

export const useGoalStore = defineStore('goals', () => {
  const goals = ref<Goal[]>([])
  const loading = ref(false)

  async function fetchGoals() {
    loading.value = true
    try {
      const res = await goalApi.list()
      goals.value = res.data
    } catch {
      // fallback to mock
      goals.value = [
        {
          id: '1',
          title: '30天小红书涨粉1000',
          type: 'annual',
          progress: 42,
          subGoals: [
            {
              id: 's1',
              title: 'Q2: 完成 20 篇高质量笔记',
              progress: 75,
              status: 'in_progress',
            },
          ],
        },
      ]
    } finally {
      loading.value = false
    }
  }

  async function breakdownGoal(goalId: string) {
    const res = await goalApi.breakdown(goalId)
    await fetchGoals()
    return res.data
  }

  async function updateGoal(goalId: string, data: { title?: string; progress?: number; status?: string }) {
    const res = await goalApi.update(goalId, data)
    const idx = goals.value.findIndex(g => g.id === goalId)
    if (idx !== -1) goals.value[idx] = { ...goals.value[idx], ...res.data }
    return res.data
  }

  async function deleteGoal(goalId: string) {
    try {
      await goalApi.delete(goalId)
      goals.value = goals.value.filter(g => g.id !== goalId)
    } catch (e: any) {
      // 目标不存在于后端时，从本地列表移除（避免残留）
      if (e?.response?.status === 404) {
        goals.value = goals.value.filter(g => g.id !== goalId)
        return
      }
      throw e
    }
  }

  return { goals, loading, fetchGoals, breakdownGoal, updateGoal, deleteGoal }
})
