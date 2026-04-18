import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || '/api',
  timeout: 10000,
})

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  },
)

// ─── Auth ───────────────────────────────────────────────
export const authApi = {
  sendCode: (phone: string) => api.post('/v1/auth/send-code', { phone }),
  verify: (phone: string, code: string) => api.post('/v1/auth/verify', { phone, code }),
}

// ─── Users ─────────────────────────────────────────────
export const userApi = {
  getMe: () => api.get('/v1/users/me'),
  updateMe: (data: any) => api.patch('/v1/users/me', data),
}

// ─── Goals ─────────────────────────────────────────────
export const goalApi = {
  list: () => api.get('/v1/goals'),
  create: (data: any) => api.post('/v1/goals', data),
  get: (id: string) => api.get(`/v1/goals/${id}`),
  update: (id: string, data: any) => api.patch(`/v1/goals/${id}`, data),
  delete: (id: string) => api.delete(`/v1/goals/${id}`),
  breakdown: (id: string) => api.post(`/v1/goals/${id}/breakdown`),
}

// ─── Knowledge ──────────────────────────────────────────
export const knowledgeApi = {
  list: () => api.get('/v1/knowledge'),
  create: (data: any) => api.post('/v1/knowledge', data),
  update: (id: string, data: any) => api.patch(`/v1/knowledge/${id}`, data),
  delete: (id: string) => api.delete(`/v1/knowledge/${id}`),
}

// ─── Tasks ─────────────────────────────────────────────
export const taskApi = {
  list: (status?: string) => api.get('/v1/tasks', { params: status ? { status } : {} }),
  create: (data: any) => api.post('/v1/tasks', data),
  get: (id: string) => api.get(`/v1/tasks/${id}`),
  update: (id: string, data: any) => api.patch(`/v1/tasks/${id}`, data),
  complete: (id: string) => api.post(`/v1/tasks/${id}/complete`),
  delete: (id: string) => api.delete(`/v1/tasks/${id}`),
  reschedule: (id: string) => api.post(`/v1/tasks/${id}/reschedule`),
  generateToday: () => api.post('/v1/tasks/today/generate'),
}

// ─── Creation ──────────────────────────────────────────
// 独立实例：百炼模型响应较慢，超时设置为 120 秒
const creationAxios = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || '/api',
  timeout: 120000,
})

creationAxios.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

creationAxios.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  },
)

export const creationApi = {
  generate: (data: { topic: string; style: string; word_count: number }) =>
    creationAxios.post('/v1/content/generate', data),
}

// ─── Reminders ──────────────────────────────────────────
export const reminderApi = {
  list: () => api.get('/v1/reminders'),
  create: (data: { title: string; time: string; repeat: string; channel: string }) =>
    api.post('/v1/reminders', data),
  update: (id: string, data: Partial<{ title: string; time: string; repeat: string; enabled: boolean }>) =>
    api.patch(`/v1/reminders/${id}`, data),
  delete: (id: string) => api.delete(`/v1/reminders/${id}`),
  test: (id: string) => api.post(`/v1/reminders/${id}/send-test`),
}

// ─── Rewards ────────────────────────────────────────────
export const rewardApi = {
  getBalance: () => api.get('/v1/rewards/balance'),
  listShop: () => api.get('/v1/rewards/shop'),
  exchange: (rewardId: string) => api.post('/v1/rewards/exchange', { reward_id: rewardId }),
}

export default api
