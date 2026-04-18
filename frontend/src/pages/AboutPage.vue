<template>
  <div class="page-container px-6 max-w-lg mx-auto">
    <AppHeader title="关于我们" showBack @back="router.push('/profile')" />

    <div class="pt-6 space-y-6">

      <!-- App Brand -->
      <div class="bg-surface-container-low rounded-3xl p-8 flex flex-col items-center gap-4">
        <div class="w-20 h-20 rounded-3xl signature-gradient flex items-center justify-center shadow-lg ambient-glow">
          <span class="material-symbols-outlined text-white text-4xl" style="font-variation-settings:'FILL'1">psychology</span>
        </div>
        <div class="text-center">
          <h2 class="font-headline font-extrabold text-2xl tracking-tight text-on-surface">节律执行助手</h2>
          <p class="font-body text-sm text-outline mt-1">AI 节律成长助教</p>
        </div>
        <div class="flex items-center gap-2 px-4 py-2 rounded-full bg-surface-container-high">
          <span class="font-label text-[10px] text-outline uppercase tracking-widest">Version</span>
          <span class="font-body text-sm text-primary font-medium">1.0.0</span>
        </div>
      </div>

      <!-- Stats -->
      <div class="grid grid-cols-3 gap-3">
        <div class="bg-surface-container-low rounded-2xl p-4 flex flex-col items-center gap-1">
          <span class="font-headline font-bold text-xl text-primary">1.2k</span>
          <span class="font-label text-[10px] text-outline uppercase tracking-widest">活跃用户</span>
        </div>
        <div class="bg-surface-container-low rounded-2xl p-4 flex flex-col items-center gap-1">
          <span class="font-headline font-bold text-xl text-secondary">98%</span>
          <span class="font-label text-[10px] text-outline uppercase tracking-widest">好评率</span>
        </div>
        <div class="bg-surface-container-low rounded-2xl p-4 flex flex-col items-center gap-1">
          <span class="font-headline font-bold text-xl text-tertiary">4.9</span>
          <span class="font-label text-[10px] text-outline uppercase tracking-widest">应用评分</span>
        </div>
      </div>

      <!-- Product Description -->
      <section>
        <h3 class="font-label text-[10px] uppercase tracking-[0.2em] text-outline px-2 mb-3">产品介绍</h3>
        <div class="bg-surface-container-low rounded-3xl p-5 space-y-4">
          <p class="font-body text-sm text-on-surface/80 leading-relaxed">
            节律执行助手是一款 AI 驱动的个人成长助手，帮助你设定目标、分解计划、管理任务、追踪成长轨迹。
          </p>
          <p class="font-body text-sm text-on-surface/80 leading-relaxed">
            通过智能分析你的行为模式，提供个性化的每日任务建议，助你在繁忙的生活中找到节奏，持续精进。
          </p>
          <div class="flex flex-wrap gap-2 pt-2">
            <span v-for="tag in tags" :key="tag"
              class="px-3 py-1 rounded-full bg-surface-container-high text-[10px] font-label text-outline uppercase tracking-widest">
              {{ tag }}
            </span>
          </div>
        </div>
      </section>

      <!-- Core Features -->
      <section>
        <h3 class="font-label text-[10px] uppercase tracking-[0.2em] text-outline px-2 mb-3">核心功能</h3>
        <div class="bg-surface-container-low rounded-3xl overflow-hidden divide-y divide-white/5">
          <div v-for="feature in features" :key="feature.title" class="px-5 py-4 flex items-start gap-4">
            <div class="w-10 h-10 rounded-2xl flex items-center justify-center flex-shrink-0" :class="feature.bgColor">
              <span class="material-symbols-outlined" :class="feature.iconColor">{{ feature.icon }}</span>
            </div>
            <div class="flex-1 min-w-0">
              <p class="font-body text-sm font-medium text-on-surface">{{ feature.title }}</p>
              <p class="font-label text-[10px] text-outline mt-0.5 leading-relaxed">{{ feature.desc }}</p>
            </div>
          </div>
        </div>
      </section>

      <!-- Links -->
      <section>
        <h3 class="font-label text-[10px] uppercase tracking-[0.2em] text-outline px-2 mb-3">相关链接</h3>
        <div class="bg-surface-container-low rounded-3xl overflow-hidden divide-y divide-white/5">
          <div
            v-for="(link, i) in links"
            :key="link.label"
            class="flex items-center justify-between px-5 py-4 cursor-pointer hover:bg-white/5 transition-colors group"
            :class="i < links.length - 1 ? 'border-b border-white/5' : ''"
            @click="handleLink(link)"
          >
            <div class="flex items-center gap-4">
              <span class="material-symbols-outlined text-primary/80">{{ link.icon }}</span>
              <span class="font-body text-sm font-medium text-on-surface">{{ link.label }}</span>
            </div>
            <span class="material-symbols-outlined text-outline group-hover:translate-x-1 transition-transform">open_in_new</span>
          </div>
        </div>
      </section>

      <!-- Team -->
      <section>
        <h3 class="font-label text-[10px] uppercase tracking-[0.2em] text-outline px-2 mb-3">开发团队</h3>
        <div class="bg-surface-container-low rounded-3xl p-5">
          <div class="flex items-center gap-4">
            <div class="w-12 h-12 rounded-full bg-surface-container-high flex items-center justify-center">
              <span class="material-symbols-outlined text-primary">code</span>
            </div>
            <div>
              <p class="font-body text-sm font-medium text-on-surface">节律执行助手 Team</p>
              <p class="font-label text-[10px] text-outline mt-0.5">全栈开发 · AI 应用</p>
            </div>
          </div>
          <div class="mt-4 pt-4 border-t border-white/5 flex gap-6">
            <div>
              <p class="font-label text-[10px] text-outline uppercase tracking-widest">技术栈</p>
              <p class="font-body text-xs text-on-surface/80 mt-1">Vue 3 · FastAPI · 百炼 AI</p>
            </div>
            <div>
              <p class="font-label text-[10px] text-outline uppercase tracking-widest">联系邮箱</p>
              <p class="font-body text-xs text-on-surface/80 mt-1">team@personalai.app</p>
            </div>
          </div>
        </div>
      </section>

      <!-- Copyright -->
      <div class="text-center pb-6">
        <p class="font-label text-[10px] text-outline/50 uppercase tracking-widest">© 2026 节律执行助手 · 让成长有迹可循</p>
      </div>

    </div>

    <BottomNav />
  </div>
</template>

<script setup lang="ts">
import AppHeader from '@/components/AppHeader.vue'
import BottomNav from '@/components/BottomNav.vue'
import { useRouter } from 'vue-router'
import { useToast } from '@/composables/useToast'

const router = useRouter()
const toast = useToast()

const tags = ['目标管理', 'AI 助手', '成长追踪', '智能提醒', '数据分析']

const features = [
  {
    title: 'AI 智能拆解',
    desc: '一键将年度目标拆解为季度、月度任务，AI 帮你规划最优路径',
    icon: 'psychology',
    iconColor: 'text-primary',
    bgColor: 'bg-primary/10',
  },
  {
    title: '今日三件事',
    desc: '每天聚焦最重要的三件事，必做 + 可做 + 保底，告别焦虑',
    icon: 'today',
    iconColor: 'text-secondary',
    bgColor: 'bg-secondary/10',
  },
  {
    title: '清债模式',
    desc: '自动识别逾期任务，触发清债机制，帮你回归正轨',
    icon: 'restart_alt',
    iconColor: 'text-tertiary',
    bgColor: 'bg-tertiary/10',
  },
  {
    title: '成长复盘',
    desc: '周/月/季度 AI 复盘，数据驱动洞察，让每一次努力都有收获',
    icon: 'insights',
    iconColor: 'text-primary',
    bgColor: 'bg-primary/10',
  },
  {
    title: '成就勋章体系',
    desc: '完成挑战解锁成就徽章，积分兑换奖励，成长更有动力',
    icon: 'emoji_events',
    iconColor: 'text-secondary',
    bgColor: 'bg-secondary/10',
  },
]

const links = [
  { label: '用户协议', icon: 'description', url: '#' },
  { label: '隐私政策', icon: 'privacy_tip', url: '#' },
  { label: '更新日志', icon: 'history', url: '#' },
  { label: '联系客服', icon: 'support_agent', url: '#' },
]

function handleLink(link: { label: string; url: string }) {
  toast.info(`「${link.label}」页面开发中`)
}
</script>
