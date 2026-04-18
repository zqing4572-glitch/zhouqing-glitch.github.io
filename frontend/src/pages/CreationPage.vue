<template>
  <div class="page-container px-6 max-w-lg mx-auto">
    <AppHeader title="节律执行助手" @settings="router.push('/settings')" />
    <div class="pt-6 space-y-8 pb-8">

      <!-- System Status -->
      <div class="flex items-center gap-3">
        <div
          class="w-2 h-2 rounded-full animate-pulse"
          :class="mockMode ? 'bg-amber-400' : 'bg-primary'"
        ></div>
        <span class="text-xs font-label uppercase tracking-widest" :class="mockMode ? 'text-amber-400' : 'text-outline'">
          {{ mockMode ? '⚠️ Mock 模式：AI 功能受限' : 'AI 创作引擎就绪' }}
        </span>
      </div>

      <!-- Input Form -->
      <div class="glass-card p-6 rounded-3xl space-y-6">

        <!-- Topic Input -->
        <div>
          <label class="font-label text-xs uppercase tracking-wider text-outline px-1 block mb-3">创作主题</label>
          <textarea
            v-model="form.topic"
            placeholder="输入你想创作的内容主题或关键词，AI 将为你构思..."
            rows="4"
            :disabled="generating"
            class="w-full bg-surface-container-lowest border-none rounded-3xl p-5 text-on-surface focus:ring-1 focus:ring-primary/50 placeholder:text-outline font-body leading-relaxed resize-none disabled:opacity-50"
          ></textarea>
        </div>

        <!-- Style Selector -->
        <div>
          <label class="font-label text-xs uppercase tracking-wider text-outline px-1 block mb-3">写作风格</label>
          <div class="flex gap-2">
            <button
              v-for="s in STYLES"
              :key="s.value"
              :disabled="generating"
              @click="form.style = s.value"
              class="flex-1 py-3 px-3 rounded-xl text-sm font-medium transition-all disabled:opacity-50"
              :class="form.style === s.value
                ? 'bg-primary/10 border border-primary/30 text-primary'
                : 'bg-surface-container-high text-outline hover:text-on-surface'"
            >
              <span class="material-symbols-outlined text-base mb-0.5 block text-center" :class="s.icon">
                {{ s.icon }}
              </span>
              {{ s.label }}
            </button>
          </div>
        </div>

        <!-- Word Count -->
        <div>
          <label class="font-label text-xs uppercase tracking-wider text-outline px-1 block mb-3">期望字数</label>
          <div class="flex items-center gap-3">
            <input
              v-model.number="form.word_count"
              type="range"
              min="200"
              max="2000"
              step="100"
              :disabled="generating"
              class="flex-1 accent-primary"
            />
            <span class="text-primary font-bold w-16 text-right tabular-nums">{{ form.word_count }} 字</span>
          </div>
        </div>

      <!-- Generate Button -->
      <button
        @click="handleGenerate"
        :disabled="generating || !form.topic.trim()"
        class="w-full py-4 signature-gradient rounded-2xl text-on-primary font-headline font-bold text-base flex items-center justify-center gap-2 active:scale-[0.98] transition-transform disabled:opacity-40 disabled:cursor-not-allowed disabled:active:scale-100"
      >
        <span v-if="generating" class="material-symbols-outlined animate-spin">progress_activity</span>
        <span v-else class="material-symbols-outlined" style="font-variation-settings:'FILL'1">auto_awesome</span>
        {{ generating ? 'AI 创作中...' : '开始创作' }}
      </button>

      <!-- Mock Mode Warning Banner -->
      <div v-if="mockMode && !hasResult" class="bg-amber-500/10 border border-amber-500/20 rounded-2xl p-4 flex items-start gap-3">
        <span class="material-symbols-outlined text-amber-400 text-xl flex-shrink-0 mt-0.5">info</span>
        <div>
          <p class="text-amber-300 text-sm font-medium mb-1">当前为 Mock 模式</p>
          <p class="text-amber-400/70 text-xs leading-relaxed">
            未检测到有效的 DASHSCOPE_API_KEY，内容为模拟数据。<br>
            请在 <code class="bg-amber-500/10 px-1 rounded text-amber-300">.env</code> 中配置有效的百炼 API Key 以启用真实 AI 生成。
          </p>
        </div>
      </div>

      <!-- Error Banner with Retry -->
      <div v-if="errorMessage" class="bg-red-500/10 border border-red-500/20 rounded-2xl p-4 flex items-start gap-3">
        <span class="material-symbols-outlined text-red-400 text-xl flex-shrink-0 mt-0.5">error</span>
        <div class="flex-1 min-w-0">
          <p class="text-red-300 text-sm font-medium mb-1">生成失败</p>
          <p class="text-red-400/70 text-xs leading-relaxed">{{ errorMessage }}</p>
        </div>
        <button
          @click="handleGenerate"
          :disabled="generating"
          class="flex-shrink-0 px-3 py-1.5 bg-red-500/20 hover:bg-red-500/30 rounded-xl text-red-300 text-xs font-medium transition-colors disabled:opacity-40"
        >
          重试
        </button>
      </div>

      </div>

      <!-- Results Section (shown only after generation) -->
      <div v-if="hasResult" class="space-y-6 animate-fade-in">

        <!-- Title -->
        <div class="bg-surface-container-low rounded-3xl p-6">
          <div class="flex items-center gap-2 mb-3">
            <span class="material-symbols-outlined text-primary text-base">title</span>
            <span class="font-label text-xs uppercase tracking-wider text-outline">生成标题</span>
          </div>
          <h3 class="font-headline font-bold text-xl leading-snug text-on-surface">{{ result.title }}</h3>
        </div>

        <!-- Content -->
        <div class="bg-surface-container-low rounded-3xl overflow-hidden">
          <div class="flex items-center justify-between px-6 py-4 border-b border-white/5">
            <div class="flex items-center gap-2">
              <span class="material-symbols-outlined text-outline text-base">article</span>
              <span class="font-label text-xs uppercase tracking-wider text-outline">生成内容</span>
            </div>
            <div class="flex items-center gap-3">
              <button
                @click="handleCopy"
                class="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-surface-container-high hover:bg-primary/10 transition-colors text-xs font-medium text-outline hover:text-primary"
              >
                <span class="material-symbols-outlined text-base">{{ copied ? 'check' : 'content_copy' }}</span>
                {{ copied ? '已复制' : '复制' }}
              </button>
              <button
                @click="handleDownload"
                class="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-surface-container-high hover:bg-primary/10 transition-colors text-xs font-medium text-outline hover:text-primary"
              >
                <span class="material-symbols-outlined text-base">download</span>
                下载
              </button>
            </div>
          </div>
          <div class="p-6">
            <p class="font-body leading-loose text-on-surface whitespace-pre-wrap">{{ result.content }}</p>
          </div>
        </div>

        <!-- Tags -->
        <div v-if="result.tags.length" class="flex flex-wrap gap-2">
          <span
            v-for="tag in result.tags"
            :key="tag"
            class="px-3 py-1.5 bg-surface-container-low rounded-full text-xs text-primary font-medium"
          >
            {{ tag }}
          </span>
        </div>

        <!-- Republish Actions -->
        <div class="glass-card rounded-3xl p-5">
          <p class="font-label text-xs uppercase tracking-wider text-outline mb-4">一键发布</p>
          <div class="flex gap-3">
            <button
              @click="handlePublishWeibo"
              :disabled="publishingWeibo || !result.content"
              class="flex-1 flex items-center justify-center gap-2 py-3 rounded-2xl bg-[#ff6f00]/10 border border-[#ff6f00]/20 text-[#ff6f00] font-bold text-sm hover:bg-[#ff6f00]/20 transition-colors disabled:opacity-40"
            >
              <span class="material-symbols-outlined text-base">public</span>
              {{ publishingWeibo ? '发布中...' : '微博' }}
            </button>
            <button
              @click="handlePublishWechat"
              :disabled="publishingWechat || !result.content"
              class="flex-1 flex items-center justify-center gap-2 py-3 rounded-2xl bg-[#07c160]/10 border border-[#07c160]/20 text-[#07c160] font-bold text-sm hover:bg-[#07c160]/20 transition-colors disabled:opacity-40"
            >
              <span class="material-symbols-outlined text-base">send</span>
              {{ publishingWechat ? '发布中...' : '公众号' }}
            </button>
            <button
              @click="handlePublishX"
              :disabled="publishingX || !result.content"
              class="flex-1 flex items-center justify-center gap-2 py-3 rounded-2xl bg-[#1da1f2]/10 border border-[#1da1f2]/20 text-[#1da1f2] font-bold text-sm hover:bg-[#1da1f2]/20 transition-colors disabled:opacity-40"
            >
              <span class="material-symbols-outlined text-base">share</span>
              {{ publishingX ? '发布中...' : 'X / Twitter' }}
            </button>
          </div>
        </div>

      </div>

      <!-- Empty State -->
      <div v-else class="text-center py-12 space-y-4">
        <div class="w-16 h-16 rounded-full bg-surface-container-low mx-auto flex items-center justify-center">
          <span class="material-symbols-outlined text-3xl text-outline">edit_note</span>
        </div>
        <p class="text-outline text-sm">填写上方主题，开始你的 AI 创作</p>
      </div>

    </div>

    <BottomNav />
  </div>
</template>

<script setup lang="ts">
import AppHeader from '@/components/AppHeader.vue'
import BottomNav from '@/components/BottomNav.vue'
import { useToast } from '@/composables/useToast'
import { creationApi } from '@/services/api'
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const toast = useToast()

const STYLES = [
  { value: '爆款', label: '爆款', icon: 'trending_up' },
  { value: '专业', label: '专业', icon: 'account_balance' },
  { value: '轻松', label: '轻松', icon: 'mood' },
]

const form = ref({
  topic: '',
  style: '爆款',
  word_count: 500,
})

const generating = ref(false)
const result = ref({ title: '', content: '', tags: [] as string[] })
const copied = ref(false)
const mockMode = ref(false)
const errorMessage = ref('')

const publishingWeibo = ref(false)
const publishingWechat = ref(false)
const publishingX = ref(false)

const hasResult = computed(() => !!(result.value.title || result.value.content))

// 启动时检查是否处于 Mock 模式
async function checkMockMode() {
  try {
    const res = await fetch('/api/v1/debug/generate')
    if (res.ok) {
      const data = await res.json()
      mockMode.value = data.mode === 'mock'
    }
  } catch {
    mockMode.value = true
  }
}

onMounted(checkMockMode)

async function handleGenerate() {
  if (!form.value.topic.trim()) {
    toast.error('请输入创作主题')
    return
  }
  if (generating.value) return
  generating.value = true
  errorMessage.value = ''  // 清除历史错误
  result.value = { title: '', content: '', tags: [] }
  console.log('[开始创作] 请求参数:', {
    topic: form.value.topic,
    style: form.value.style,
    word_count: form.value.word_count,
  })
  try {
    const res = await creationApi.generate({
      topic: form.value.topic,
      style: form.value.style,
      word_count: form.value.word_count,
    })
    const data = res.data

    // 同步 mock 模式状态
    if (data.mock !== undefined) {
      mockMode.value = !!data.mock
    }

    // 统一响应结构：success 字段
    if (data.success === true || data.success === undefined) {
      errorMessage.value = ''  // 清除历史错误
      result.value.title = data.title || ''
      result.value.content = data.content || ''
      result.value.tags = data.tags || []

      if (data.mock) {
        toast.info('当前为 Mock 模式：未配置有效的 DASHSCOPE_API_KEY，内容为模拟数据')
      } else if (!result.value.content) {
        toast.error('生成内容为空，请检查 AI 服务配置')
      } else {
        toast.success('内容生成完成！')
      }
    } else {
      // 错误响应
      const code = data.errorCode || ''
      const msg = data.errorMessage || ''
      const displayMsg = buildErrorMessage(code, msg)
      toast.error(displayMsg)
      console.error('[开始创作] 生成失败:', data)
    }
  } catch (e: any) {
    const status = e?.response?.status
    const data = e?.response?.data
    const code = data?.errorCode || ''
    const msg = data?.errorMessage || data?.detail || ''

    console.error('[开始创作] 请求异常:', { status, code, msg })

    // 优先用 errorCode
    if (code) {
      errorMessage.value = buildErrorMessage(code, msg)
    } else if (status === 401) {
      errorMessage.value = '认证失败，请重新登录'
    } else if (status === 404) {
      errorMessage.value = '生成接口不存在，请检查路由配置'
    } else if (status === 422) {
      errorMessage.value = '请求参数不正确，请检查输入内容'
    } else if (status === 0 || !status) {
      errorMessage.value = '后端服务未启动或无法连接'
    } else {
      errorMessage.value = `生成失败 (${status})：${msg || '请稍后重试'}`
    }
  } finally {
    generating.value = false
  }
}

function buildErrorMessage(code: string, msg: string): string {
  const map: Record<string, string> = {
    BACKEND_UNAVAILABLE: '后端服务未启动或无法连接',
    ROUTE_NOT_FOUND: '生成接口不存在，请检查路由配置',
    INVALID_PAYLOAD: '请求参数不正确，请检查前后端字段',
    ENV_MISSING: '缺少必要环境变量，请检查 .env 配置',
    MODEL_PROVIDER_ERROR: `AI 服务调用失败：${msg}。请检查 DASHSCOPE_API_KEY 是否有效`,
    NETWORK_TIMEOUT: '请求超时，请稍后重试',
    INTERNAL_SERVER_ERROR: `后端内部错误：${msg}`,
  }
  return map[code] || msg || '生成失败，请稍后重试'
}

async function handleCopy() {
  if (!result.value.content) return
  try {
    await navigator.clipboard.writeText(
      `${result.value.title}\n\n${result.value.content}`
    )
    copied.value = true
    toast.success('已复制到剪贴板')
    setTimeout(() => { copied.value = false }, 2000)
  } catch {
    toast.error('复制失败，请手动选择内容')
  }
}

function handleDownload() {
  if (!result.value.content) return
  const full = `${result.value.title}\n\n${result.value.content}\n\n${result.value.tags.join(' ')}`
  const blob = new Blob([full], { type: 'text/plain;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `${result.value.title.slice(0, 20) || '创作内容'}.txt`
  a.click()
  URL.revokeObjectURL(url)
  toast.success('文件已下载')
}

async function handlePublishWeibo() {
  if (!result.value.content) return
  publishingWeibo.value = true
  toast.info('正在打开微博发布页面...')
  try {
    const text = `${result.value.title}\n\n${result.value.content.slice(0, 2000)}`
    const url = `https://weibo.com/compose?_KEEPRU=new&content=${encodeURIComponent(text)}`
    window.open(url, '_blank')
    toast.success('微博页面已打开，请粘贴内容发布')
  } catch {
    toast.error('微博发布功能暂不可用')
  } finally {
    publishingWeibo.value = false
  }
}

async function handlePublishWechat() {
  if (!result.value.content) return
  publishingWechat.value = true
  try {
    const fullContent = `${result.value.title}\n\n${result.value.content}\n\n${result.value.tags.join(' ')}`
    const blob = new Blob([fullContent], { type: 'text/plain;charset=utf-8' })
    const url = URL.createObjectURL(blob)
    window.open(url, '_blank')
    toast.success('内容已导出，请在公众号后台粘贴发布')
  } catch {
    toast.error('公众号发布功能暂不可用')
  } finally {
    publishingWechat.value = false
  }
}

async function handlePublishX() {
  if (!result.value.content) return
  publishingX.value = true
  try {
    const text = `${result.value.title}\n\n${result.value.content.slice(0, 280)}`
    const url = `https://twitter.com/intent/tweet?text=${encodeURIComponent(text)}`
    window.open(url, '_blank')
    toast.success('X 页面已打开，请粘贴内容发布')
  } catch {
    toast.error('X 发布功能暂不可用')
  } finally {
    publishingX.value = false
  }
}
</script>

<style scoped>
@keyframes fade-in {
  from { opacity: 0; transform: translateY(12px); }
  to { opacity: 1; transform: translateY(0); }
}
.animate-fade-in {
  animation: fade-in 0.4s ease-out;
}
</style>
