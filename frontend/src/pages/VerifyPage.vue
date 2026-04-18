<template>
  <div class="min-h-screen bg-background flex flex-col items-center px-6 pt-24 pb-12 max-w-md mx-auto relative overflow-hidden">
    <div class="absolute -right-20 top-40 w-64 h-64 signature-gradient blur-[100px] opacity-10 rounded-full pointer-events-none"></div>
    <div class="mb-12 w-full">
      <div class="flex items-baseline gap-3 mb-2">
        <h2 class="font-headline text-3xl font-extrabold tracking-tighter text-on-surface">输入验证码</h2>
        <div class="bg-tertiary-container/20 px-2 py-1 rounded-md border border-tertiary/10">
          <span class="font-label text-[10px] font-bold text-tertiary tracking-wider uppercase">[Mock] 123456</span>
        </div>
      </div>
      <p class="text-on-surface-variant text-sm leading-relaxed">
        验证码已发送至 <span class="text-on-surface font-medium">+86 {{ maskedPhone }}</span>
      </p>
    </div>

    <!-- OTP Input -->
    <div class="w-full grid grid-cols-6 gap-3 mb-8">
      <input
        v-for="(_, i) in 6"
        :key="i"
        :ref="el => { if (el) otpInputs[i] = el as HTMLInputElement }"
        type="text"
        inputmode="numeric"
        maxlength="1"
        class="aspect-[48/56] flex items-center justify-center bg-surface-container-low rounded-xl border-b-2 text-center text-2xl font-headline font-bold text-primary focus:outline-none"
        :class="i === 0 ? 'border-primary shadow-lg shadow-primary/5' : 'border-outline-variant'"
        :value="otp[i]"
        @input="handleOtpInput($event, i)"
        @keydown="handleOtpKeydown($event, i)"
      />
    </div>

    <!-- Error -->
    <p v-if="errorMsg" class="text-error text-sm mb-4 text-center">{{ errorMsg }}</p>

    <!-- Info -->
    <div class="flex items-center gap-2 px-4 py-3 bg-surface-container-low rounded-2xl w-full mb-8">
      <span class="material-symbols-outlined text-primary text-sm">info</span>
      <span class="text-xs text-on-surface-variant">请在 10 分钟内完成验证。</span>
    </div>

    <!-- Actions -->
    <div class="w-full space-y-4 mt-auto">
      <button
        @click="handleVerify"
        :disabled="!canVerify || verifying"
        class="w-full py-4 rounded-xl signature-gradient text-on-primary font-headline font-bold flex items-center justify-center gap-2 disabled:opacity-40"
      >
        <span v-if="verifying" class="material-symbols-outlined animate-spin">progress_activity</span>
        {{ verifying ? '验证中...' : '验证' }}
      </button>
      <button
        @click="handleResend"
        :disabled="countdown > 0"
        class="w-full py-4 rounded-xl border border-outline-variant/20 bg-surface-container-high/30 flex items-center justify-center gap-2 text-outline font-semibold disabled:opacity-40"
      >
        <span class="material-symbols-outlined text-lg">sync</span>
        <span>{{ countdown > 0 ? `${countdown}秒后可重新发送` : '重新发送' }}</span>
      </button>
      <p class="text-center text-xs text-outline/50">
        收不到验证码？
        <button @click="router.push('/login')" class="text-primary/70 hover:text-primary">返回登录</button>
      </p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { authApi } from '@/services/api'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const phone = ref('')
const otp = ref(['','','','','',''])
const countdown = ref(60)
const verifying = ref(false)
const errorMsg = ref('')

const maskedPhone = computed(() => {
  if (!phone.value) return '***'
  return phone.value.slice(0, 3) + '****' + phone.value.slice(7)
})

const fullCode = computed(() => otp.value.join(''))
const canVerify = computed(() => fullCode.value.length === 6)

onMounted(() => {
  const savedPhone = sessionStorage.getItem('pending_phone')
  if (savedPhone) {
    phone.value = savedPhone
  } else {
    router.replace('/login')
    return
  }

  const timer = setInterval(() => {
    countdown.value--
    if (countdown.value <= 0) clearInterval(timer)
  }, 1000)
})

async function handleVerify() {
  if (!canVerify.value || verifying.value) return
  verifying.value = true
  errorMsg.value = ''
  try {
    const res = await authApi.verify(phone.value, fullCode.value)
    const { access_token, user_id, nickname, profile_complete } = res.data
    authStore.setToken(access_token, {
      id: user_id,
      phone: phone.value,
      nickname: nickname,
      isPro: false,
      uid: user_id.slice(0, 8),
    })
    sessionStorage.removeItem('pending_phone')
    if (profile_complete) {
      router.push('/')
    } else {
      router.push('/onboarding')
    }
  } catch (e: any) {
    errorMsg.value = e.response?.data?.detail || '验证码错误'
  } finally {
    verifying.value = false
  }
}

async function handleResend() {
  if (countdown.value > 0) return
  try {
    await authApi.sendCode(phone.value)
    countdown.value = 60
  } catch {
    errorMsg.value = '发送失败'
  }
}

const otpInputs = ref<(HTMLInputElement | null)[]>([])
function focusInput(index: number) {
  otpInputs.value[index]?.focus()
}
function handleOtpInput(e: Event, index: number) {
  const target = e.target as HTMLInputElement
  const value = target.value
  if (value.length > 0) {
    otp.value[index] = value[value.length - 1]
    if (index < 5) {
      setTimeout(() => focusInput(index + 1), 0)
    }
  }
}
function handleOtpKeydown(e: KeyboardEvent, index: number) {
  if (e.key === 'Backspace') {
    if (otp.value[index]) {
      otp.value[index] = ''
    } else if (index > 0) {
      otp.value[index - 1] = ''
      focusInput(index - 1)
    }
  }
}
</script>
