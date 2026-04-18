import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { User } from '@/types'
import { userApi } from '@/services/api'

export const useAuthStore = defineStore('auth', () => {
  const user = ref<User | null>(null)
  const token = ref<string | null>(localStorage.getItem('token'))

  function setToken(newToken: string, newUser?: User) {
    token.value = newToken
    localStorage.setItem('token', newToken)
    if (newUser) {
      user.value = newUser
    }
  }

  async function fetchMe() {
    if (!token.value) return
    try {
      const res = await userApi.getMe()
      user.value = res.data
    } catch {
      // token invalid
    }
  }

  async function updateMe(data: Partial<User>) {
    const res = await userApi.updateMe(data)
    user.value = res.data
    return res.data
  }

  function logout() {
    token.value = null
    user.value = null
    localStorage.removeItem('token')
  }

  function isLoggedIn() {
    return !!token.value
  }

  return { user, token, setToken, fetchMe, updateMe, logout, isLoggedIn }
})
