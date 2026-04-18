import { defineStore } from 'pinia'
import { ref } from 'vue'
import { rewardApi } from '@/services/api'

export const useRewardStore = defineStore('rewards', () => {
  const points = ref(0)
  const totalEarned = ref(0)
  const achievements = ref<any[]>([])
  const streak = ref(0)
  const loading = ref(false)

  async function fetchBalance() {
    try {
      const res = await rewardApi.getBalance()
      points.value = res.data.points
      totalEarned.value = res.data.total_earned
    } catch {
      // ignore
    }
  }

  async function fetchAchievements() {
    loading.value = true
    try {
      const res = await rewardApi.listShop()
      if (res.data && res.data.length > 0) {
        achievements.value = res.data.map((r: any) => ({
          id: r.id,
          name: r.name,
          nameCn: r.name,
          description: r.description || '',
          icon: r.icon || 'emoji_events',
          rarity: r.rarity || 'common',
          unlocked: false,
        }))
      } else {
        // Fallback mock achievements
        achievements.value = [
          { id: '1', name: '初学者', nameCn: '初学者', description: '完成第一个任务', icon: 'star', rarity: 'common', unlocked: false },
          { id: '2', name: '任务达人', nameCn: '任务达人', description: '累计完成10个任务', icon: 'task_alt', rarity: 'common', unlocked: false },
          { id: '3', name: '连胜勇士', nameCn: '连胜勇士', description: '连续7天完成任务', icon: 'local_fire_department', rarity: 'rare', unlocked: false },
          { id: '4', name: '目标粉碎者', nameCn: '目标粉碎者', description: '完成第一个目标', icon: 'flag', rarity: 'common', unlocked: false },
          { id: '5', name: '知识猎人', nameCn: '知识猎人', description: '收藏5篇文章', icon: 'auto_stories', rarity: 'common', unlocked: false },
          { id: '6', name: '创作者', nameCn: '创作者', description: '使用AI创作功能', icon: 'edit_note', rarity: 'common', unlocked: false },
          { id: '7', name: '清债大师', nameCn: '清债大师', description: '清除所有逾期任务', icon: 'cleaning_services', rarity: 'epic', unlocked: false },
          { id: '8', name: '完美主义者', nameCn: '完美主义者', description: '连续30天完成所有任务', icon: 'workspace_premium', rarity: 'legend', unlocked: false },
        ]
      }
    } catch {
      // ignore
    } finally {
      loading.value = false
    }
  }

  async function init() {
    await Promise.all([fetchBalance(), fetchAchievements()])
  }

  return { points, totalEarned, achievements, streak, loading, fetchBalance, fetchAchievements, init }
})
