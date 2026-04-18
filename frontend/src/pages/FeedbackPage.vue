<template>
  <div class="page-container px-6 max-w-lg mx-auto">
    <AppHeader title="意见反馈" showBack @back="router.back()" />

    <div class="pt-6 space-y-6">

      <!-- Category Selection -->
      <section>
        <h3 class="font-label text-[10px] uppercase tracking-[0.2em] text-outline px-2 mb-3">问题类型</h3>
        <div class="grid grid-cols-2 gap-3">
          <button
            v-for="cat in categories"
            :key="cat.value"
            class="py-3 px-4 rounded-2xl border text-center transition-all active:scale-95"
            :class="selectedCategory === cat.value
              ? 'border-primary bg-primary/10 text-primary font-medium'
              : 'border-outline/30 bg-surface-container-low text-on-surface'"
            @click="selectedCategory = cat.value"
          >
            <span class="material-symbols-outlined text-lg block mb-1">{{ cat.icon }}</span>
            <span class="font-body text-xs">{{ cat.label }}</span>
          </button>
        </div>
      </section>

      <!-- Feedback Content -->
      <section>
        <h3 class="font-label text-[10px] uppercase tracking-[0.2em] text-outline px-2 mb-3">反馈内容 <span class="text-error">*</span></h3>
        <div class="bg-surface-container-low rounded-3xl p-5">
          <textarea
            v-model="content"
            :placeholder="placeholderText"
            class="w-full bg-transparent text-on-surface font-body text-sm resize-none outline-none placeholder:text-outline"
            rows="6"
            maxlength="500"
          ></textarea>
          <div class="flex justify-end mt-2">
            <span class="font-label text-[10px] text-outline">{{ content.length }} / 500</span>
          </div>
        </div>
      </section>

      <!-- Contact Info (Optional) -->
      <section>
        <h3 class="font-label text-[10px] uppercase tracking-[0.2em] text-outline px-2 mb-3">联系方式（选填）</h3>
        <div class="bg-surface-container-low rounded-3xl p-5 space-y-4">
          <div>
            <label class="font-label text-[10px] text-outline uppercase tracking-widest block mb-2">邮箱</label>
            <input
              v-model="email"
              type="email"
              placeholder="your@email.com"
              class="w-full bg-transparent text-on-surface font-body text-sm outline-none placeholder:text-outline border-b border-white/10 pb-2"
            />
          </div>
          <div>
            <label class="font-label text-[10px] text-outline uppercase tracking-widest block mb-2">微信（选填）</label>
            <input
              v-model="wechat"
              type="text"
              placeholder="方便我们联系你"
              class="w-full bg-transparent text-on-surface font-body text-sm outline-none placeholder:text-outline border-b border-white/10 pb-2"
            />
          </div>
        </div>
        <p class="font-label text-[10px] text-outline/60 px-2 mt-2">留下联系方式，更快获得问题反馈</p>
      </section>

      <!-- Screenshot Upload -->
      <section>
        <h3 class="font-label text-[10px] uppercase tracking-[0.2em] text-outline px-2 mb-3">截图（选填）</h3>
        <div
          class="bg-surface-container-low rounded-3xl border-2 border-dashed border-outline/30 p-8 flex flex-col items-center justify-center gap-3 cursor-pointer hover:border-primary/50 transition-colors"
          @click="triggerFileInput"
          @dragover.prevent
          @drop.prevent="handleDrop"
        >
          <span class="material-symbols-outlined text-outline text-3xl">add_photo_alternate</span>
          <p class="font-body text-xs text-outline text-center">
            点击添加截图<br />
            <span class="text-[10px] opacity-60">支持 PNG、JPG、WebP，最大 5MB</span>
          </p>
          <input ref="fileInput" type="file" accept="image/*" class="hidden" @change="handleFileChange" />
        </div>
        <div v-if="previewUrl" class="mt-3 relative">
          <img :src="previewUrl" class="w-full max-h-48 object-contain rounded-2xl bg-surface-container-low" />
          <button
            class="absolute top-2 right-2 w-6 h-6 rounded-full bg-black/60 flex items-center justify-center"
            @click="removeImage"
          >
            <span class="material-symbols-outlined text-white" style="font-size:14px">close</span>
          </button>
        </div>
      </section>

      <!-- Submit Button -->
      <button
        @click="handleSubmit"
        :disabled="submitting || !content.trim()"
        class="w-full py-4 signature-gradient rounded-2xl text-on-primary font-bold flex items-center justify-center gap-2 active:scale-95 transition-transform disabled:opacity-40"
      >
        <span v-if="submitting" class="material-symbols-outlined animate-spin">progress_activity</span>
        <span v-else class="material-symbols-outlined">send</span>
        {{ submitting ? '提交中...' : '提交反馈' }}
      </button>

      <!-- Tips -->
      <div class="bg-surface-container-low rounded-3xl p-5 flex items-start gap-3">
        <span class="material-symbols-outlined text-secondary mt-0.5">tips_and_updates</span>
        <div class="space-y-1">
          <p class="font-body text-xs text-on-surface">反馈有奖</p>
          <p class="font-label text-[10px] text-outline">采纳有效建议的用户，将获得 20 积分奖励，感谢你的每一次反馈！</p>
        </div>
      </div>

    </div>

    <BottomNav />
  </div>
</template>

<script setup lang="ts">
import AppHeader from '@/components/AppHeader.vue'
import BottomNav from '@/components/BottomNav.vue'
import { useRouter } from 'vue-router'
import { ref, computed } from 'vue'
import { useToast } from '@/composables/useToast'

const router = useRouter()
const toast = useToast()

const categories = [
  { value: 'bug', label: '功能异常', icon: 'bug_report' },
  { value: 'suggest', label: '功能建议', icon: 'lightbulb' },
  { value: 'content', label: '内容问题', icon: 'article' },
  { value: 'other', label: '其他问题', icon: 'more_horiz' },
]

const selectedCategory = ref('suggest')
const content = ref('')
const email = ref('')
const wechat = ref('')
const previewUrl = ref('')
const fileInput = ref<HTMLInputElement | null>(null)
const submitting = ref(false)

const placeholders: Record<string, string> = {
  bug: '请描述你遇到的问题，最好能提供操作步骤和截图...',
  suggest: '分享你的功能建议，让产品变得更好...',
  content: '告诉我们哪里有错误或需要改进...',
  other: '请详细描述你的问题或想法...',
}

const placeholderText = computed(() => placeholders[selectedCategory.value] || '')

function triggerFileInput() {
  fileInput.value?.click()
}

function handleFileChange(e: Event) {
  const file = (e.target as HTMLInputElement).files?.[0]
  if (file) processFile(file)
}

function handleDrop(e: DragEvent) {
  const file = e.dataTransfer?.files?.[0]
  if (file) processFile(file)
}

function processFile(file: File) {
  if (file.size > 5 * 1024 * 1024) {
    toast.error('图片大小不能超过 5MB')
    return
  }
  previewUrl.value = URL.createObjectURL(file)
}

function removeImage() {
  previewUrl.value = ''
}

async function handleSubmit() {
  if (!content.value.trim()) {
    toast.error('请填写反馈内容')
    return
  }
  submitting.value = true
  try {
    await new Promise(resolve => setTimeout(resolve, 1200))
    toast.success('反馈已提交，感谢你的建议！')
    router.back()
  } catch {
    toast.error('提交失败，请重试')
  } finally {
    submitting.value = false
  }
}
</script>
