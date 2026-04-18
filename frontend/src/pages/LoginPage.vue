<template>
  <div class="min-h-screen bg-background flex flex-col px-6 pt-12 pb-10 max-w-[450px] mx-auto relative overflow-hidden">
    <!-- Ambient Background -->
    <div class="absolute -top-24 -right-24 w-64 h-64 signature-gradient opacity-10 blur-[80px] rounded-full pointer-events-none"></div>
    <div class="absolute top-1/2 -left-32 w-80 h-80 bg-secondary opacity-5 blur-[100px] rounded-full pointer-events-none"></div>

    <!-- Header -->
    <header class="flex justify-between items-center mb-16">
      <span class="text-primary font-label text-[11px] tracking-[0.2em] font-bold uppercase">节律执行助手</span>
      <span class="text-outline font-label text-[11px]">帮助</span>
    </header>

    <!-- Hero Content -->
    <section class="mb-12">
      <h1 class="font-headline text-[36px] leading-tight font-extrabold tracking-tight text-on-surface mb-4">
        让 AI 成为你<br />最好的成长伙伴
      </h1>
      <p class="text-on-surface-variant text-sm leading-relaxed">
        输入手机号，开启你的专属节奏成长计划
      </p>
    </section>

    <!-- Login Form -->
    <section class="flex-1 space-y-4">
      <div>
        <label class="font-label text-[10px] uppercase tracking-widest text-outline block mb-3">手机号</label>
        <div class="flex items-center gap-3">
          <div class="flex items-center gap-2 bg-surface-container-low px-4 py-4 rounded-2xl">
            <span class="text-on-surface font-medium">+86</span>
            <span class="material-symbols-outlined text-outline text-lg">expand_more</span>
          </div>
          <input
            v-model="phone"
            type="tel"
            maxlength="11"
            placeholder="请输入手机号"
            class="flex-1 bg-surface-container-low px-5 py-4 rounded-2xl text-on-surface placeholder:text-outline focus:outline-none focus:ring-2 focus:ring-primary/30 transition-all"
          />
        </div>
      </div>

      <div>
        <label class="font-label text-[10px] uppercase tracking-widest text-outline block mb-3">验证码</label>
        <div class="flex gap-3">
          <input
            v-model="code"
            type="text"
            maxlength="6"
            placeholder="请输入验证码"
            class="flex-1 bg-surface-container-low px-5 py-4 rounded-2xl text-on-surface placeholder:text-outline focus:outline-none focus:ring-2 focus:ring-primary/30 transition-all"
          />
          <button
            @click="sendCode"
            :disabled="countdown > 0 || sendingCode"
            class="px-5 py-4 rounded-2xl border border-outline-variant/20 bg-surface-container-low text-primary font-semibold text-sm whitespace-nowrap disabled:text-outline transition-all flex items-center gap-1"
          >
            <span v-if="sendingCode" class="material-symbols-outlined text-sm animate-spin">progress_activity</span>
            {{ countdown > 0 ? `${countdown}s` : (sendingCode ? '发送中' : '发送验证码') }}
          </button>
        </div>
        <p v-if="sentCode" class="text-[10px] text-tertiary mt-2 font-label">[Mock] 固定验证码：123456</p>
        <p v-if="errorMsg" class="text-[10px] text-error mt-2">{{ errorMsg }}</p>
      </div>
    </section>

    <!-- CTA -->
    <footer class="mt-auto pt-10 space-y-4">
      <button
        @click="handleLogin"
        :disabled="!canLogin || loggingIn"
        class="w-full py-4 rounded-[12px] signature-gradient text-on-primary font-headline font-bold text-[16px] flex items-center justify-center gap-2 ambient-glow transition-all disabled:opacity-40 disabled:cursor-not-allowed"
        :class="canLogin ? 'active:scale-[0.98]' : ''"
      >
        <span v-if="loggingIn" class="material-symbols-outlined animate-spin">progress_activity</span>
        {{ loggingIn ? '登录中...' : '登录 / 注册' }}
        <span v-if="!loggingIn" class="material-symbols-outlined text-[20px]">arrow_forward</span>
      </button>
      <p class="text-center text-[10px] text-outline">
        登录即表示同意
        <button class="text-primary underline">《用户协议》</button> 和
        <button class="text-primary underline">《隐私政策》</button>
      </p>
    </footer>

    <!-- Grain Texture -->
    <div class="fixed inset-0 pointer-events-none opacity-[0.03] z-[100]"
      style="background-image: url('https://lh3.googleusercontent.com/aida-public/AB6AXuD4wPEcWDBNcAYCrBdLcUv4SO2qpqi9LcXB7hYsqSiKg8WU9g4cwmIUOKiHpWR-CLh8-OJPV6uwLxobEjnFVcJcNr0lXkyK7hhkv1IOy7iw5ts2S22_6r_K_WIy5ydTS5KZ7gKL_mS4sl8BDn7Y1R7AfCGujTt6SyYoKHvXjCotXzKfzUZT5cckFjqYdh9jCdrnuEXRDb6FTLfKRGqBn3o8_bp7wx-WZkoUhoblH3e5k36e00d0b7r56y2LyseWPbdZuSL2OTXxlk5N');">
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { authApi } from '@/services/api'

const router = useRouter()
const authStore = useAuthStore()

const phone = ref('')
const code = ref('')
const pendingPhone = ref('')
const countdown = ref(0)
const sentCode = ref(false)
const sendingCode = ref(false)
const loggingIn = ref(false)
const errorMsg = ref('')

const canLogin = computed(() => phone.value.length === 11 && code.value.length === 6)

async function sendCode() {
  if (countdown.value > 0 || sendingCode.value) return
  if (phone.value.length !== 11) {
    errorMsg.value = '请输入正确的手机号'
    return
  }
  errorMsg.value = ''
  sendingCode.value = true
  try {
    const res = await authApi.sendCode(phone.value)
    sentCode.value = true
    pendingPhone.value = phone.value
    countdown.value = 60
    const timer = setInterval(() => {
      countdown.value--
      if (countdown.value <= 0) clearInterval(timer)
    }, 1000)
    // Store phone for verify page
    sessionStorage.setItem('pending_phone', phone.value)
    // Navigate to verify page
    router.push('/verify')
    // Mock: show the code from response in dev
    if (res.data?.code) {
      // already shown in UI via sentCode
    }
  } catch (e: any) {
    errorMsg.value = e.response?.data?.detail || '发送验证码失败'
  } finally {
    sendingCode.value = false
  }
}

async function handleLogin() {
  if (!canLogin.value || loggingIn.value) return
  errorMsg.value = ''
  loggingIn.value = true
  try {
    const res = await authApi.verify(phone.value, code.value)
    const { access_token, user_id, nickname, profile_complete } = res.data
    authStore.setToken(access_token, {
      id: user_id,
      phone: phone.value,
      nickname: nickname,
      isPro: false,
      uid: user_id.slice(0, 8),
    })
    // Clear pending phone
    sessionStorage.removeItem('pending_phone')
    // Navigate based on profile completion
    if (profile_complete) {
      router.push('/')
    } else {
      router.push('/onboarding')
    }
  } catch (e: any) {
    errorMsg.value = e.response?.data?.detail || '登录失败，请检查验证码'
  } finally {
    loggingIn.value = false
  }
}
</script>
