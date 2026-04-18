export interface User {
  id: string
  phone: string
  nickname: string
  avatar?: string
  isPro: boolean
  uid: string
  role?: string
  profile_complete?: boolean
}

export interface Goal {
  id: string
  title: string
  type: 'annual' | 'quarterly' | 'monthly'
  progress: number
  status?: string
  subGoals?: SubGoal[]
  children?: SubGoal[]
}

export interface SubGoal {
  id: string
  title: string
  progress: number
  status: 'pending' | 'in_progress' | 'done'
  type?: string
}

export interface Task {
  id: string
  title: string
  type: 'required' | 'optional' | 'fallback'
  status: 'pending' | 'done' | 'overdue'
  dueTime?: string
  due_time?: string
  due_date?: string
  time?: string  // alias for dueTime
  pts: number
  source: 'ai' | 'manual'
  completedAt?: string
  completed_at?: string
  rescheduleCount?: number
  reschedule_count?: number
}

export interface KnowledgeItem {
  id: string
  title: string
  source: string
  sourceIcon: string
  summary: string
  tags: string[]
  savedAt: string
}

export interface Achievement {
  id: string
  name: string
  nameCn: string
  rarity: 'rare' | 'epic' | 'legend'
  unlocked: boolean
  icon: string
}

export interface Reminder {
  id: string
  title: string
  time: string
  repeat: string
  enabled: boolean
  channel?: string
  wecom_webhook?: string
  feishu_webhook?: string
  dingtalk_webhook?: string
}

export interface Review {
  week: number
  completionRate: number
  trend: number
  highlights: string[]
  improvements: string[]
  suggestions: string[]
}
