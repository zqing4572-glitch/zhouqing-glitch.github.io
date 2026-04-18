<template>
  <div class="page-container px-6 max-w-lg mx-auto">
    <AppHeader title="成就中心" @settings="router.push('/settings')" />
    <div class="pt-6 space-y-8">

      <!-- Points Hero -->
      <section class="relative">
        <div class="flex justify-between items-end mb-4">
          <div class="space-y-1">
            <span class="text-[10px] uppercase tracking-widest font-semibold text-primary font-label">当前余额</span>
            <h2 class="text-6xl font-extrabold font-headline tracking-tighter text-on-surface">
              {{ rewardStore.points }} <span class="text-xl text-primary-fixed-dim">积分</span>
            </h2>
          </div>
          <div class="h-12 w-32 flex items-end gap-1 pb-2">
            <div class="bg-primary/20 w-full h-[20%] rounded-t-sm"></div>
            <div class="bg-primary/40 w-full h-[40%] rounded-t-sm"></div>
            <div class="bg-primary/30 w-full h-[30%] rounded-t-sm"></div>
            <div class="bg-primary/60 w-full h-[70%] rounded-t-sm"></div>
            <div class="bg-primary w-full h-[100%] rounded-t-sm"></div>
          </div>
        </div>
        <div class="bg-surface-container-high rounded-3xl p-6 achievement-card relative overflow-hidden">
          <div class="absolute top-0 right-0 w-32 h-32 bg-primary/5 rounded-full blur-3xl -mr-16 -mt-16"></div>
          <div class="flex items-center justify-between relative z-10">
            <div>
              <p class="text-on-surface-variant text-sm mb-1">距离下一等级还需</p>
              <p class="text-primary font-bold">{{ nextLevelPoints }} 积分</p>
            </div>
            <div class="text-right">
              <span class="text-xs font-label uppercase tracking-widest text-secondary">{{ currentLevel.label }}</span>
            </div>
          </div>
          <div class="mt-4 h-1.5 w-full bg-surface-container-lowest rounded-full overflow-hidden">
            <div class="h-full bg-gradient-to-r from-cyan-500 to-purple-500 rounded-full" :style="`width: ${levelProgress}%`"></div>
          </div>
        </div>
      </section>

      <!-- Achievement Wall -->
      <section>
        <div class="flex justify-between items-center mb-6">
          <h3 class="font-headline font-bold text-xl text-on-surface">勋章墙</h3>
          <span class="text-xs text-primary font-label cursor-pointer" @click="showAllAchievements = !showAllAchievements">
            {{ showAllAchievements ? '收起' : '查看全部' }}
          </span>
        </div>
        <div class="grid grid-cols-3 gap-4">
          <div
            v-for="achievement in displayAchievements"
            :key="achievement.id"
            class="p-4 rounded-2xl flex flex-col items-center text-center space-y-3"
            :class="achievement.unlocked ? 'bg-surface-container-low achievement-unlocked' : 'bg-surface-container-lowest opacity-40'"
          >
            <div
              class="w-16 h-16 rounded-full flex items-center justify-center"
              :class="achievement.unlocked ? getRarityBg(achievement.rarity) : 'bg-surface-container-high border border-outline-variant/10'"
            >
              <span
                v-if="achievement.unlocked"
                class="material-symbols-outlined text-3xl"
                :style="`font-variation-settings: 'FILL' 1;`"
                :class="getRarityColor(achievement.rarity)"
              >{{ achievement.icon }}</span>
              <span v-else class="material-symbols-outlined text-3xl text-outline">lock</span>
            </div>
            <div class="space-y-0.5">
              <p class="text-[10px] font-bold uppercase tracking-tighter" :class="achievement.unlocked ? getRarityColor(achievement.rarity) : 'text-outline'">
                {{ achievement.unlocked ? getRarityLabel(achievement.rarity) : '未解锁' }}
              </p>
              <p class="text-xs font-bold text-on-surface">{{ achievement.nameCn }}</p>
            </div>
          </div>
        </div>
      </section>

      <!-- Leaderboard -->
      <section class="pb-8">
        <h3 class="font-headline font-bold text-xl text-on-surface mb-6">排行榜</h3>
        <div class="bg-surface-container rounded-[24px] overflow-hidden">
          <!-- Current User -->
          <div class="bg-primary/10 px-6 py-4 flex items-center gap-4">
            <span class="text-primary font-bold italic w-6">14</span>
            <img class="w-10 h-10 rounded-full object-cover border-2 border-primary" :src="userAvatar" alt="avatar" />
            <div class="flex-1">
              <p class="text-sm font-bold text-on-surface">我</p>
              <p class="text-[10px] text-primary uppercase font-label">活跃天数: {{ rewardStore.streak }} 天</p>
            </div>
            <div class="text-right">
              <p class="text-sm font-black text-primary">{{ rewardStore.points }}</p>
            </div>
          </div>
          <!-- Top 3 -->
          <div
            v-for="(ranker, i) in leaderboard"
            :key="ranker.name"
            class="px-6 py-4 flex items-center gap-4"
            :class="i < leaderboard.length - 1 ? 'border-b border-white/5' : ''"
          >
            <span class="font-black italic w-6 text-lg" :class="getRankColor(i + 1)">{{ i + 1 }}</span>
            <img class="w-10 h-10 rounded-full object-cover" :src="ranker.avatar" :alt="ranker.name" />
            <div class="flex-1">
              <p class="text-sm font-bold text-on-surface">{{ ranker.name }}</p>
            </div>
            <div class="text-right">
              <p class="text-sm font-black text-on-surface">{{ ranker.points.toLocaleString() }}</p>
            </div>
          </div>
        </div>
      </section>

    </div>

    <BottomNav />
  </div>
</template>

<script setup lang="ts">
import AppHeader from '@/components/AppHeader.vue'
import BottomNav from '@/components/BottomNav.vue'
import { useRewardStore } from '@/stores/rewards'
import { useAuthStore } from '@/stores/auth'
import { computed, onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const rewardStore = useRewardStore()
const authStore = useAuthStore()
const showAllAchievements = ref(false)

onMounted(() => {
  rewardStore.init()
})

const displayAchievements = computed(() => {
  return showAllAchievements.value
    ? rewardStore.achievements
    : rewardStore.achievements.slice(0, 6)
})

const userAvatar = computed(() =>
  authStore.user?.avatar ||
  'https://lh3.googleusercontent.com/aida-public/AB6AXuCZxdJaRzN8kLSKAcJlWsYRHBffMzmHBQm2G28DCSR51nopH3gxR0iFnXe0T7lfFMMZq7zZ6UItFZVaQ3362EdhKqG0fzdy26TMnFXruV7FPIGwqhF9GXz6FKqHrxruZwKWJ8OAvmHukn8nJJCoGfCgadQDkkjzgRyCsENiLAx3hYZNf30AQxAdMI-BX4HAs6k8KcQkxg-9GDbNvcIoGCkdi4pn257PuFiQXbZUlNluwbTTC4zpT6cj8H_06o-25dzniEtjBXYNjj3N'
)

// Level system: each level needs 500 points
const levels = [
  { min: 0, label: '等级 1: 新人' },
  { min: 500, label: '等级 2: 探索者' },
  { min: 1000, label: '等级 3: 进阶者' },
  { min: 2000, label: '等级 4: 开拓者' },
  { min: 5000, label: '等级 5: 大师' },
]

const currentLevel = computed(() => {
  let level = levels[0]
  for (const l of levels) {
    if (rewardStore.points >= l.min) level = l
  }
  return level
})

const nextLevelIndex = computed(() => {
  const idx = levels.findIndex(l => l.min > rewardStore.points)
  return idx === -1 ? levels.length - 1 : idx
})

const nextLevelPoints = computed(() => {
  const idx = nextLevelIndex.value
  if (idx === levels.length - 1) return 0
  const nextMin = levels[idx].min
  return nextMin - rewardStore.points
})

const levelProgress = computed(() => {
  const idx = nextLevelIndex.value
  if (idx === 0) {
    const min = levels[0].min
    if (min === 0) return 0
    return Math.min(100, (rewardStore.points / min) * 100)
  }
  const prevMin = levels[idx - 1].min
  const nextMin = levels[idx].min
  if (nextMin === prevMin) return 0
  return Math.min(100, ((rewardStore.points - prevMin) / (nextMin - prevMin)) * 100)
})

function getRarityColor(rarity: string) {
  const map: Record<string, string> = {
    rare: 'text-tertiary',
    epic: 'text-primary',
    legend: 'text-secondary',
  }
  return map[rarity] || 'text-outline'
}

function getRarityBg(rarity: string) {
  const map: Record<string, string> = {
    rare: 'bg-gradient-to-br from-tertiary/20 to-tertiary/5 border border-tertiary/20',
    epic: 'bg-gradient-to-br from-primary/20 to-primary/5 border border-primary/20',
    legend: 'bg-gradient-to-br from-secondary/20 to-secondary/5 border border-secondary/20',
  }
  return map[rarity] || 'bg-surface-container-high'
}

function getRarityLabel(rarity: string) {
  const map: Record<string, string> = { rare: '稀有', epic: '史诗', legend: '传奇' }
  return map[rarity] || '普通'
}

function getRankColor(rank: number) {
  if (rank === 1) return 'text-tertiary'
  if (rank === 2) return 'text-outline'
  if (rank === 3) return 'text-orange-700'
  return 'text-on-surface-variant'
}

const leaderboard = [
  { name: 'Alex River', points: 1482, avatar: 'https://lh3.googleusercontent.com/aida-public/AB6AXuAwV57nG5HiOvJtM3TNwnicY7S46BDRg19QdGY9VxFoLbqYAVRNncjBjwt8pcBf8bHZ67DzZvolLiaVYXZ2PrnXj2mK4j3MQVU5tUrdRgD78nOpAHh5kGK-M1kKytj61UGzyzrL2BAAoJKYXcF3UL43WimW2D7u7KgVJejZRc7DbwPxQyKuRxYqP3-x8UqKghwgzihxvUrZ1UZufLApnsfIU71Gir6-IttB91vPOIQXOvysRxi8HZrWN0YUbM2vZznuCkag_w1x0ukZ' },
  { name: 'Jordan Smith', points: 1240, avatar: 'https://lh3.googleusercontent.com/aida-public/AB6AXuBZnflMG_YLjlL_qj-76_83nG7s-p9uDRVS_1aBIqSb-TeGPK7Qz3Q14n3vAIT7hQPGrqUxS6jTSyCbHxyObypSAW6i2kaAsefm7UYhla016_SPqDU2bDn9POK_DgEKZ14BpcWlvnTuVVVpnNVim_aM3hliV5VgILAeiPPFWmhFU97449oH8n9_YNajPG3a0-Dql0FFSppzdOYOVfe_n3fM91asqo8TBApAu6lZhY-8jf66MfBc7x4lomK8vPFLkJ19ZOCsh_z69hd2' },
  { name: 'Maya Chen', points: 1115, avatar: 'https://lh3.googleusercontent.com/aida-public/AB6AXuDffknXLw_SSSnFHdbfMMtj_cYLv_eE2hM3pmlZE5n2emPsUXzAMHjW_CyFgpCtZCOsm1h4PmvVNgu-n-nWCnQV_6cejnA6T1Vp28vbZ4JUBeihNjddATjPgmfcocWYQpMPbu7Unhz4_vm5BOymDLWCmAhAEaxcCeNKJ9g-HY68KHwnv5R7pVcxUY4dqPgr9QRmMTi8S9gL1BBpAUJXuNDMe1CR1bATi3f6CyD6hWGVaVNUMdonGFXRcorBA9iKn4ITc7gjcMdXdK5m' },
]
</script>

<style scoped>
.achievement-card::before {
  content: '';
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 2px;
  background: linear-gradient(90deg, transparent, #4cd7f6, transparent);
}
</style>
