<template>
  <div class="page-container px-6 max-w-lg mx-auto">
    <AppHeader title="节律执行助手" showBack @back="router.push('/growth')" />

    <div class="pt-6 space-y-6">
      <!-- Quarter Selector -->
      <div class="flex gap-3 overflow-x-auto pb-2">
        <button
          v-for="q in quarters"
          :key="q.label"
          @click="activeQuarter = q.label"
          class="flex-shrink-0 px-5 py-3 rounded-2xl font-medium text-sm transition-all border-2"
          :class="activeQuarter === q.label
            ? 'bg-primary/10 border-primary text-primary'
            : 'bg-surface-container-low border-transparent text-outline'"
        >
          {{ q.label }}
        </button>
      </div>

      <!-- Quarter Overview Card -->
      <div class="bg-surface-container-low rounded-3xl p-6">
        <div class="flex items-center justify-between mb-4">
          <div>
            <p class="font-label text-[10px] text-outline uppercase tracking-widest">当前季度</p>
            <h2 class="font-headline font-bold text-2xl mt-1">{{ activeQuarter }}</h2>
          </div>
          <div class="text-right">
            <p class="font-label text-[10px] text-outline uppercase tracking-widest">完成率</p>
            <p class="font-headline font-bold text-3xl text-primary mt-1">{{ currentData.pct }}</p>
          </div>
        </div>
        <div class="w-full h-2 bg-surface-container-high rounded-full overflow-hidden">
          <div
            class="h-full rounded-full bg-primary transition-all duration-500"
            :style="`width: ${currentData.pct}`"
          ></div>
        </div>
        <div class="flex justify-between mt-2">
          <span class="font-label text-[10px] text-outline">{{ currentData.start }}</span>
          <span class="font-label text-[10px] text-outline">{{ currentData.end }}</span>
        </div>
      </div>

      <!-- Monthly Breakdown -->
      <section>
        <h3 class="font-headline font-bold text-lg mb-4">月度目标</h3>
        <div class="space-y-3">
          <div
            v-for="month in currentData.months"
            :key="month.label"
            class="bg-surface-container-low rounded-2xl p-5"
          >
            <div class="flex items-center justify-between mb-3">
              <div class="flex items-center gap-3">
                <span class="material-symbols-outlined text-primary">calendar_view_month</span>
                <span class="font-body font-medium text-sm">{{ month.label }}</span>
                <span
                  v-if="month.current"
                  class="text-[10px] px-2 py-0.5 rounded-full bg-primary/10 text-primary font-bold"
                >
                  进行中
                </span>
              </div>
              <span class="font-headline font-bold text-primary">{{ month.pct }}</span>
            </div>
            <div class="w-full h-1.5 bg-surface-container-high rounded-full overflow-hidden">
              <div
                class="h-full rounded-full bg-primary"
                :style="`width: ${month.pct}`"
              ></div>
            </div>
            <div v-if="month.tasks && month.tasks.length > 0" class="mt-3 space-y-2">
              <div
                v-for="task in month.tasks"
                :key="task.id"
                class="flex items-center gap-3 pl-2"
              >
                <div class="w-2 h-2 rounded-full flex-shrink-0"
                  :class="task.done ? 'bg-primary' : 'bg-surface-container-high'"
                ></div>
                <span
                  class="font-body text-xs flex-1"
                  :class="task.done ? 'text-outline line-through' : 'text-on-surface'"
                >
                  {{ task.title }}
                </span>
                <span class="font-label text-[10px] text-outline">{{ task.due }}</span>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- Quarterly Tasks -->
      <section>
        <h3 class="font-headline font-bold text-lg mb-4">季度任务</h3>
        <div v-if="currentData.tasks.length > 0" class="space-y-3">
          <div
            v-for="task in currentData.tasks"
            :key="task.id"
            class="bg-surface-container-low rounded-2xl p-5 flex items-start gap-4"
          >
            <div class="pt-0.5">
              <div
                class="w-5 h-5 rounded-full border-2 flex items-center justify-center cursor-pointer transition-all"
                :class="task.done ? 'bg-primary border-primary' : 'border-outline'"
                @click="toggleTask(task)"
              >
                <span v-if="task.done" class="material-symbols-outlined text-on-primary" style="font-size:14px">check</span>
              </div>
            </div>
            <div class="flex-1">
              <p class="font-body text-sm" :class="task.done ? 'text-outline line-through' : ''">
                {{ task.title }}
              </p>
              <div class="flex items-center gap-3 mt-1">
                <span class="text-[10px] text-outline font-label">{{ task.due }}</span>
                <span v-if="task.ai" class="text-[10px] px-1.5 py-0.5 rounded bg-primary/10 text-primary font-bold">AI</span>
              </div>
            </div>
            <span class="font-label text-[10px] text-tertiary font-bold">+{{ task.pts }}</span>
          </div>
        </div>
        <div v-else class="text-center py-8">
          <span class="material-symbols-outlined text-outline text-3xl">task_alt</span>
          <p class="text-outline text-sm mt-2">暂无季度任务</p>
        </div>
      </section>

      <!-- AI Insights -->
      <section>
        <h3 class="font-headline font-bold text-lg mb-4">AI 季度洞察</h3>
        <div class="bg-surface-container-low rounded-3xl p-5 space-y-4">
          <div class="flex items-start gap-3">
            <div class="w-8 h-8 rounded-xl bg-primary/10 flex items-center justify-center flex-shrink-0">
              <span class="material-symbols-outlined text-primary text-lg" style="font-variation-settings:'FILL'1">psychology</span>
            </div>
            <div class="flex-1">
              <p class="font-body text-sm font-medium text-on-surface">完成进度分析</p>
              <p class="font-label text-[10px] text-outline mt-1 leading-relaxed">
                {{ currentData.insight }}
              </p>
            </div>
          </div>
          <div class="flex items-start gap-3">
            <div class="w-8 h-8 rounded-xl bg-secondary/10 flex items-center justify-center flex-shrink-0">
              <span class="material-symbols-outlined text-secondary text-lg" style="font-variation-settings:'FILL'1">tips_and_updates</span>
            </div>
            <div class="flex-1">
              <p class="font-body text-sm font-medium text-on-surface">下月建议</p>
              <p class="font-label text-[10px] text-outline mt-1 leading-relaxed">
                {{ currentData.suggestion }}
              </p>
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
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const activeQuarter = ref('Q2 (进行中)')

const quarters = [
  { label: 'Q1', pct: '85%', start: '2026-01-01', end: '2026-03-31' },
  { label: 'Q2 (进行中)', pct: '62%', start: '2026-04-01', end: '2026-06-30' },
  { label: 'Q3', pct: '0%', start: '2026-07-01', end: '2026-09-30' },
  { label: 'Q4', pct: '0%', start: '2026-10-01', end: '2026-12-31' },
]

const quarterData: Record<string, {
  pct: string
  start: string
  end: string
  months: Array<{
    label: string
    pct: string
    current: boolean
    tasks?: Array<{ id: string; title: string; done: boolean; due: string }>
  }>
  tasks: Array<{ id: string; title: string; done: boolean; due: string; pts: number; ai?: boolean }>
  insight: string
  suggestion: string
}> = {
  Q1: {
    pct: '85%',
    start: '2026-01-01',
    end: '2026-03-31',
    months: [
      { label: '1月', pct: '100%', current: false },
      { label: '2月', pct: '80%', current: false },
      { label: '3月', pct: '75%', current: false },
    ],
    tasks: [],
    insight: 'Q1 整体完成率 85%，1月目标全部达成，2-3月略有波动，主要受春节假期影响。建议保持 1 月的执行节奏。',
    suggestion: 'Q2 建议在月初重新校准目标优先级，确保核心目标不受干扰。',
  },
  'Q2 (进行中)': {
    pct: '62%',
    start: '2026-04-01',
    end: '2026-06-30',
    months: [
      { label: '4月', pct: '90%', current: false },
      { label: '5月', pct: '45%', current: false },
      { label: '6月', pct: '20%', current: true },
    ],
    tasks: [
      { id: '1', title: '市场调研与确定副业方向', done: true, due: '4月15日', pts: 50 },
      { id: '2', title: '学习相关技能并准备资源', done: false, due: '5月31日', pts: 60, ai: true },
      { id: '3', title: '启动副业并开始运营', done: false, due: '6月30日', pts: 80 },
    ],
    insight: 'Q2 当前完成率 62%。4月执行效率较高，但 5-6 月进度放缓，需要关注时间管理和任务优先级调整。',
    suggestion: '建议每天留出 2 小时专注时间，优先推进核心子目标，避免低价值任务占用精力。',
  },
  Q3: {
    pct: '0%',
    start: '2026-07-01',
    end: '2026-09-30',
    months: [
      { label: '7月', pct: '0%', current: false },
      { label: '8月', pct: '0%', current: false },
      { label: '9月', pct: '0%', current: false },
    ],
    tasks: [],
    insight: 'Q3 尚未开始。建议在 Q2 结束后进行一次完整复盘，再制定 Q3 目标。',
    suggestion: 'Q3 建议设置更具挑战性的目标，并在月初进行一次目标校准会议。',
  },
  Q4: {
    pct: '0%',
    start: '2026-10-01',
    end: '2026-12-31',
    months: [
      { label: '10月', pct: '0%', current: false },
      { label: '11月', pct: '0%', current: false },
      { label: '12月', pct: '0%', current: false },
    ],
    tasks: [],
    insight: 'Q4 是年度收官季度，建议重点关注年度核心目标的达成情况，年底做好总结和下一年度规划。',
    suggestion: 'Q4 建议提前规划，为年度总结做准备，同时预留时间处理遗留任务。',
  },
}

const currentData = computed(() => quarterData[activeQuarter.value])

function toggleTask(task: { id: string }) {
  const q = quarterData[activeQuarter.value]
  const t = q.tasks.find(t => t.id === task.id)
  if (t) t.done = !t.done
  const m = q.months.flatMap(month => month.tasks || [])
  const mt = m.find(t => t.id === task.id)
  if (mt) mt.done = !mt.done
}
</script>
