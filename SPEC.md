# AI 节律成长助教 MVP — 全栈架构规范文档

> 技术栈：Nuxt 3 + Vue 3 + TypeScript + Tailwind CSS + shadcn/ui + SQLite + better-sqlite3 + 百炼（通义千问）  
> 版本：v0.1 MVP  
> 日期：2026-04-12

---

## 1. 系统架构说明

### 1.1 整体架构

```
┌─────────────────────────────────────────────────────────────────┐
│                         前端 (Nuxt 3 SSR)                        │
│   Pages / Components / Composables / Stores (Pinia) / Assets    │
└────────────────────────────┬────────────────────────────────────┘
                              │ HTTP / REST API
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                     API Server (Nuxt Server Routes)             │
│   路由：auth, profile, goals, tasks, plans, reminders,           │
│        rewards, reviews, ai, config                             │
└────────────────────────────┬────────────────────────────────────┘
                              │ Service Layer
        ┌─────────────────────┼─────────────────────┐
        ▼                     ▼                     ▼
┌───────────────┐   ┌─────────────────┐   ┌─────────────────┐
│  AI Service   │   │  Task Service   │   │ Reminder Service│
│ (百炼/通义千问) │   │                 │   │                 │
└───────┬───────┘   └────────┬────────┘   └────────┬────────┘
        │                    │                    │
        └────────────────────┼────────────────────┘
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                   Data Layer (better-sqlite3)                  │
│     Repositories / Models (Pydantic-like TS types)             │
│     Database: SQLite (单文件，存储在 ./data/app.db)              │
└─────────────────────────────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                   External Integrations                         │
│   ├─ 百炼 SDK（通义千问 Qwen）：AI 生成                          │
│   ├─ 企业微信 Webhook：提醒通知                                  │
│   └─ 短信网关（预留）：手机号验证码登录                           │
└─────────────────────────────────────────────────────────────────┘
```

### 1.2 核心分层

| 层次 | 职责 | 技术选型 |
|------|------|----------|
| **展示层** | 页面渲染、用户交互、状态管理 | Nuxt 3 Pages + Vue 3 Composition API + Pinia |
| **API 层** | 路由分发、请求校验、响应封装 | Nuxt Server Routes (`server/api/`) |
| **Service 层** | 业务逻辑、AI 生成、任务调度 | TypeScript Class / Composables |
| **Repository 层** | 数据访问、SQL 执行、事务管理 | better-sqlite3 + 自定义 ORM Wrapper |
| **数据模型层** | 类型定义、表结构、关联关系 | TypeScript Interface + Zod Schema |

### 1.3 关键设计决策

**① 前后端同构**：使用 Nuxt 3 的 SSR 模式，前端页面与 API 服务共存于同一项目中，降低部署复杂度（MVP 阶段）。

**② SQLite 选型理由**：MVP 阶段数据量可控，SQLite 无需独立数据库服务，`better-sqlite3` 为同步 API，性能好且配置简单。数据量超过 1 万条 / 秒时可平滑迁移至 PostgreSQL。

**③ AI 服务集成**：统一通过 `AIService` 调用百炼（通义千问 Qwen-Max），prompt 模板集中管理，支持未来切换模型。

**④ 提醒引擎**：基于数据库轮询（每分钟 cron）+ 企业微信 webhook 推送，不引入独立消息队列。

**⑤ 状态管理**：Pinia Store 按功能域划分（auth, profile, goals, tasks, plans, reminders, rewards, reviews），SSR 场景使用 `defineStore` 的 `pinia` 插件。

---

## 2. 页面结构树

```
/                          # 首页（未登录 → 落地页 / 已登录 → 今日）
├── /login                 # 手机号登录页
├── /verify                # 验证码确认页
│
├── /welcome              # 欢迎页（首次登录 / 新用户）
│
├── /onboarding           # 建档流程（5 步）
│   ├── /onboarding/step-1  # 基础信息（昵称、头像、生日、职业）
│   ├── /onboarding/step-2  # 成长诉求（我要成为.../ 最想改变...）
│   ├── /onboarding/step-3  # 时间偏好（起床/入睡/可用时段）
│   ├── /onboarding/step-4  # 提醒渠道（企业微信绑定）
│   └── /onboarding/step-5  # 确认画像 + 启动
│
├── /map                   # 成长地图页（年/季/月目标总览）
│
├── /today                 # 今日三件事页
│   ├── /today/plan          # 生成/查看今日计划
│   └── /today/report        # 今日完成报告
│
├── /week                  # 周计划页（本周目标 + 每日分配）
│   ├── /week/[date]        # 周内每日详情
│   └── /week/edit          # 周计划编辑
│
├── /month                 # 月计划页（月度里程碑 + 进度）
│
├── /tasks                 # 任务管理总览
│   ├── /tasks/[id]         # 任务详情
│   ├── /tasks/new          # 新建任务
│   └── /tasks/reschedule    # 延期申请
│
├── /debt                  # 清债模式页
│   ├── /debt/dashboard      # 债务概览
│   └── /debt/clear         # 一键清债
│
├── /reminders             # 提醒中心页
│   ├── /reminders/schedule  # 提醒排程
│   └── /reminders/history   # 提醒历史
│
├── /rewards               # 奖励中心页
│   ├── /rewards/store       # 积分商城
│   └── /rewards/achievements # 成就墙
│
├── /reviews               # 复盘中心
│   ├── /reviews/weekly     # 周复盘
│   ├── /reviews/monthly    # 月复盘
│   └── /reviews/quarterly  # 季度复盘
│
├── /report                # 成长报告页（综合数据）
│
└── /settings              # 设置页
    ├── /settings/profile    # 个人信息
    ├── /settings/preferences # 偏好设置
    ├── /settings/channels    # 提醒渠道接入
    └── /settings/ai          # AI 生成偏好
```

### 路由守卫

```
游客（未登录）  → /login, /verify（拦截 → redirect to /login）
首次建档用户    → /today（拦截 → redirect to /welcome）
未建档用户      → 所有页面（拦截 → redirect to /onboarding）
已建档用户      → 全部页面开放
```

---

## 3. 数据表设计

> SQLite 数据库文件：`./data/app.db`  
> 统一使用 `better-sqlite3`，同步 API，事务包裹写操作。

### 3.1 核心实体关系图（ER）

```
users (1) ────────── (1) user_profiles
  │                        │
  │                        │
  └── (1) user_time_preferences
  │
  ├── (N) goals (年目标)
  │     └── (N) milestones (里程碑)
  │           └── (N) tasks (任务)
  │                 └── (N) task_reschedules
  │
  ├── (N) daily_plans (日计划)
  │     └── (N) daily_plan_tasks
  │
  ├── (N) weekly_plans (周计划)
  │     └── (N) weekly_plan_tasks
  │
  ├── (N) monthly_plans (月计划)
  │     └── (N) monthly_plan_tasks
  │
  ├── (N) debt_tasks (清债任务)
  │
  ├── (N) reminders (提醒配置)
  │     └── (N) reminder_logs (发送日志)
  │
  ├── (N) rewards (奖励定义)
  │     └── (N) reward_records (用户领取记录)
  │
  ├── (N) achievements (成就)
  │     └── (N) user_achievements (用户解锁记录)
  │
  ├── (N) review_reports (复盘报告)
  │
  └── (N) ai_generation_logs (AI 生成日志)
  │
  └── (N) config_settings (用户配置)

daily_plans ────── (N) tasks (via daily_plan_tasks)
weekly_plans ───── (N) tasks (via weekly_plan_tasks)
monthly_plans ──── (N) tasks (via monthly_plan_tasks)
```

### 3.2 表结构定义

#### 表 1: users（用户主表）

```sql
CREATE TABLE users (
  id            TEXT PRIMARY KEY,        -- UUID v4
  phone         TEXT UNIQUE NOT NULL,     -- 手机号（登录凭证）
  nickname      TEXT,
  avatar_url    TEXT,
  status        TEXT DEFAULT 'active',    -- active | suspended | deleted
  created_at    DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at    DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

#### 表 2: user_profiles（用户画像）

```sql
CREATE TABLE user_profiles (
  id              TEXT PRIMARY KEY,
  user_id         TEXT UNIQUE NOT NULL REFERENCES users(id),
  growth_goal     TEXT NOT NULL,         -- "我要成为..." 开放式描述
  pain_points     TEXT NOT NULL,         -- "最想改变..." 痛点描述
  focus_areas     TEXT,                  -- JSON: ["职业发展", "健康管理"]
  energy_pattern  TEXT,                  -- morning | afternoon | evening | flexible
  timezone        TEXT DEFAULT 'Asia/Shanghai',
  onboarding_step INTEGER DEFAULT 0,     -- 建档完成度 0-5
  ai_persona      TEXT,                  -- JSON: AI 画像（生成后存储）
  created_at      DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at      DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

#### 表 3: user_time_preferences（时间偏好）

```sql
CREATE TABLE user_time_preferences (
  id              TEXT PRIMARY KEY,
  user_id         TEXT UNIQUE NOT NULL REFERENCES users(id),
  wake_up_time    TEXT DEFAULT '07:00',
  sleep_time      TEXT DEFAULT '23:00',
  work_start      TEXT DEFAULT '09:00',
  work_end        TEXT DEFAULT '18:00',
  available_slots TEXT,                  -- JSON: [{"day":"Mon","slots":["09:00-12:00"]}]
  preferred_days  TEXT,                  -- JSON: ["Mon","Tue","Wed","Thu","Fri"]
  created_at      DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at      DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

#### 表 4: goals（目标）

```sql
CREATE TABLE goals (
  id            TEXT PRIMARY KEY,
  user_id       TEXT NOT NULL REFERENCES users(id),
  type          TEXT NOT NULL,           -- annual | quarterly | monthly | weekly
  title         TEXT NOT NULL,
  description   TEXT,
  status        TEXT DEFAULT 'active',    -- active | achieved | abandoned | expired
  parent_goal_id TEXT,                   -- 上级目标（年→季→月→周）
  priority      INTEGER DEFAULT 3,       -- 1=最高 5=最低
  start_date    DATE,
  end_date      DATE,
  progress      INTEGER DEFAULT 0,        -- 0-100
  ai_insight    TEXT,                    -- AI 对目标的解读
  created_at    DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at    DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

#### 表 5: milestones（里程碑）

```sql
CREATE TABLE milestones (
  id            TEXT PRIMARY KEY,
  goal_id       TEXT NOT NULL REFERENCES goals(id),
  title         TEXT NOT NULL,
  description   TEXT,
  status        TEXT DEFAULT 'pending',  -- pending | reached | overdue
  due_date      DATE,
  order_index   INTEGER DEFAULT 0,
  created_at    DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at    DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

#### 表 6: tasks（任务）

```sql
CREATE TABLE tasks (
  id            TEXT PRIMARY KEY,
  user_id       TEXT NOT NULL REFERENCES users(id),
  milestone_id  TEXT REFERENCES milestones(id),
  title         TEXT NOT NULL,
  description   TEXT,
  priority      TEXT DEFAULT 'medium',   -- high | medium | low
  difficulty    INTEGER DEFAULT 2,       -- 1-5 星难度
  estimated_minutes INTEGER,            -- 预计耗时（分钟）
  actual_minutes INTEGER,               -- 实际耗时
  status        TEXT DEFAULT 'todo',     -- todo | in_progress | done | skipped | deferred
  defer_count   INTEGER DEFAULT 0,       -- 延期次数
  last_defer_date DATE,
  category      TEXT,                    -- work | health | learning | life | other
  energy_level  TEXT DEFAULT 'medium',  -- high | medium | low（精力要求）
  deadline      DATETIME,
  completed_at  DATETIME,
  plan_date     DATE,                   -- 计划完成日期
  is_ai_generated BOOLEAN DEFAULT FALSE,
  ai_source     TEXT,                   -- daily_plan | weekly_plan | manual | debt_clear
  debt_mode     BOOLEAN DEFAULT FALSE,  -- 是否来自清债模式
  created_at    DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at    DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

#### 表 7: task_reschedules（任务延期记录）

```sql
CREATE TABLE task_reschedules (
  id            TEXT PRIMARY KEY,
  task_id       TEXT NOT NULL REFERENCES tasks(id),
  user_id       TEXT NOT NULL REFERENCES users(id),
  from_date     DATE NOT NULL,
  to_date       DATE NOT NULL,
  reason        TEXT,
  triggered_debt_mode BOOLEAN DEFAULT FALSE,
  created_at    DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

#### 表 8: daily_plans（每日计划）

```sql
CREATE TABLE daily_plans (
  id            TEXT PRIMARY KEY,
  user_id       TEXT NOT NULL REFERENCES users(id),
  plan_date     DATE UNIQUE NOT NULL,
  must_do_tasks TEXT,                   -- JSON: [taskId, ...] 必做
  can_do_tasks  TEXT,                   -- JSON: [taskId, ...] 可做
  fallback_tasks TEXT,                  -- JSON: [taskId, ...] 保底
  energy_score  INTEGER DEFAULT 5,       -- 当日精力值 1-10
  ai_summary    TEXT,                   -- AI 生成的计划说明
  status        TEXT DEFAULT 'generated', -- generated | in_progress | completed
  completed_count INTEGER DEFAULT 0,
  total_count   INTEGER DEFAULT 0,
  created_at    DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at    DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

#### 表 9: weekly_plans（周计划）

```sql
CREATE TABLE weekly_plans (
  id            TEXT PRIMARY KEY,
  user_id       TEXT NOT NULL REFERENCES users(id),
  week_start    DATE NOT NULL,          -- 周一日期
  week_end      DATE NOT NULL,          -- 周日日期
  title         TEXT,
  focus_tasks   TEXT,                   -- JSON: [taskId, ...]
  ai_insight    TEXT,
  status        TEXT DEFAULT 'generated',
  completion_rate INTEGER DEFAULT 0,
  created_at    DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at    DATETIME DEFAULT CURRENT_TIMESTAMP,
  UNIQUE(user_id, week_start)
);
```

#### 表 10: monthly_plans（月计划）

```sql
CREATE TABLE monthly_plans (
  id            TEXT PRIMARY KEY,
  user_id       TEXT NOT NULL REFERENCES users(id),
  year_month    TEXT NOT NULL,         -- "2026-04"
  title         TEXT,
  focus_tasks   TEXT,                  -- JSON: [taskId, ...]
  milestones    TEXT,                  -- JSON: [{id, title, due}]
  ai_insight    TEXT,
  status        TEXT DEFAULT 'generated',
  completion_rate INTEGER DEFAULT 0,
  created_at    DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at    DATETIME DEFAULT CURRENT_TIMESTAMP,
  UNIQUE(user_id, year_month)
);
```

#### 表 11: debt_tasks（清债任务）

```sql
CREATE TABLE debt_tasks (
  id            TEXT PRIMARY KEY,
  user_id       TEXT NOT NULL REFERENCES users(id),
  task_id       TEXT NOT NULL REFERENCES tasks(id),
  original_date DATE NOT NULL,         -- 原本应完成日期
  debt_days     INTEGER DEFAULT 0,      -- 逾期天数
  debt_score    INTEGER DEFAULT 0,      -- 债务分 = 逾期天数 × 难度系数
  status        TEXT DEFAULT 'pending', -- pending | cleared | expired
  cleared_at    DATETIME,
  created_at    DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

#### 表 12: reminders（提醒配置）

```sql
CREATE TABLE reminders (
  id            TEXT PRIMARY KEY,
  user_id       TEXT NOT NULL REFERENCES users(id),
  task_id       TEXT REFERENCES tasks(id),  -- nullable 表示是系统级提醒
  reminder_type TEXT NOT NULL,               -- pre | start | overdue | bedtime | daily_3_things
  channel       TEXT DEFAULT 'in_app',      -- in_app | wechat_work | email
  minutes_before INTEGER DEFAULT 30,
  scheduled_at  DATETIME,                    -- 精确调度时间
  is_active     BOOLEAN DEFAULT TRUE,
  last_sent_at  DATETIME,
  created_at    DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at    DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

#### 表 13: reminder_logs（提醒发送日志）

```sql
CREATE TABLE reminder_logs (
  id            TEXT PRIMARY KEY,
  reminder_id   TEXT NOT NULL REFERENCES reminders(id),
  user_id       TEXT NOT NULL REFERENCES users(id),
  task_id       TEXT REFERENCES tasks(id),
  channel       TEXT NOT NULL,
  status        TEXT NOT NULL,             -- sent | failed | read
  error_message TEXT,
  sent_at       DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

#### 表 14: rewards（奖励定义）

```sql
CREATE TABLE rewards (
  id            TEXT PRIMARY KEY,
  name          TEXT NOT NULL,
  description   TEXT,
  type          TEXT NOT NULL,             -- points | badge | title | custom
  icon          TEXT,                      -- emoji 或图片URL
  points_cost   INTEGER DEFAULT 0,
  is_active     BOOLEAN DEFAULT TRUE,
  criteria      TEXT,                      -- JSON: 触发条件
  created_at    DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

#### 表 15: reward_records（奖励领取记录）

```sql
CREATE TABLE reward_records (
  id            TEXT PRIMARY KEY,
  user_id       TEXT NOT NULL REFERENCES users(id),
  reward_id     TEXT NOT NULL REFERENCES rewards(id),
  points_earned INTEGER DEFAULT 0,
  points_spent  INTEGER DEFAULT 0,
  balance       INTEGER,                   -- 当下积分余额
  source        TEXT,                     -- task_completed | daily_streak | achievement | redemption
  source_id     TEXT,                     -- 关联任务/成就ID
  created_at    DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

#### 表 16: achievements（成就定义）

```sql
CREATE TABLE achievements (
  id            TEXT PRIMARY KEY,
  code          TEXT UNIQUE NOT NULL,      -- e.g. "FIRST_TASK", "WEEK_STREAK_7"
  name          TEXT NOT NULL,
  description   TEXT,
  icon          TEXT,
  rarity        TEXT DEFAULT 'common',    -- common | rare | epic | legendary
  points_bonus  INTEGER DEFAULT 0,
  criteria      TEXT NOT NULL,            -- JSON: 解锁条件
  is_active     BOOLEAN DEFAULT TRUE,
  created_at    DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

#### 表 17: user_achievements（用户成就）

```sql
CREATE TABLE user_achievements (
  id            TEXT PRIMARY KEY,
  user_id       TEXT NOT NULL REFERENCES users(id),
  achievement_id TEXT NOT NULL REFERENCES achievements(id),
  unlocked_at   DATETIME DEFAULT CURRENT_TIMESTAMP,
  progress      INTEGER DEFAULT 0,        -- 当前进度
  is_notified   BOOLEAN DEFAULT FALSE,
  UNIQUE(user_id, achievement_id)
);
```

#### 表 18: review_reports（复盘报告）

```sql
CREATE TABLE review_reports (
  id            TEXT PRIMARY KEY,
  user_id       TEXT NOT NULL REFERENCES users(id),
  type          TEXT NOT NULL,             -- weekly | monthly | quarterly
  period_start  DATE NOT NULL,
  period_end    DATE NOT NULL,
  tasks_total   INTEGER DEFAULT 0,
  tasks_done    INTEGER DEFAULT 0,
  tasks_deferred INTEGER DEFAULT 0,
  completion_rate INTEGER DEFAULT 0,
  top_category  TEXT,
  ai_insights   TEXT,                     -- AI 生成的复盘洞察
  ai_suggestions TEXT,                    -- AI 下一步建议
  highlights    TEXT,                     -- 高光时刻
  lowlights     TEXT,                     -- 低谷时刻
  mood_trend    TEXT,                     -- JSON: 心情趋势
  created_at    DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

#### 表 19: ai_generation_logs（AI 生成日志）

```sql
CREATE TABLE ai_generation_logs (
  id            TEXT PRIMARY KEY,
  user_id       TEXT NOT NULL REFERENCES users(id),
  generation_type TEXT NOT NULL,          -- daily_plan | weekly_plan | profile | review | task_suggestion
  prompt        TEXT NOT NULL,
  response      TEXT,
  model         TEXT,                     -- qwen-max | qwen-plus | ...
  tokens_used   INTEGER,
  latency_ms    INTEGER,
  status        TEXT DEFAULT 'success',   -- success | failed
  error_message TEXT,
  created_at    DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

#### 表 20: config_settings（用户配置）

```sql
CREATE TABLE config_settings (
  id            TEXT PRIMARY KEY,
  user_id       TEXT NOT NULL REFERENCES users(id),
  key           TEXT NOT NULL,
  value         TEXT,
  updated_at    DATETIME DEFAULT CURRENT_TIMESTAMP,
  UNIQUE(user_id, key)
);
```

---

## 4. Service 拆分

每个 Service 聚焦单一职责，独立可测试。

### 4.1 Service 清单

```
server/services/
├── auth/
│   ├── AuthService.ts           # 登录/注册/验证码/会话管理
│   └── WechatService.ts         # 企业微信 Webhook 推送
│
├── user/
│   ├── ProfileService.ts        # 用户画像 CRUD、AI 画像生成
│   ├── TimePreferenceService.ts  # 时间偏好管理
│   └── OnboardingService.ts      # 建档流程状态管理
│
├── goal/
│   ├── GoalService.ts           # 目标 CRUD + 上下级关联
│   ├── MilestoneService.ts       # 里程碑管理
│   └── GoalDecomposeService.ts   # AI 目标拆解（年→季→月→周）
│
├── task/
│   ├── TaskService.ts            # 任务 CRUD + 状态流转
│   ├── TaskRescheduleService.ts   # 延期逻辑 + 触发清债
│   ├── DebtTaskService.ts         # 清债任务管理
│   └── TaskSuggestionService.ts   # AI 任务推荐
│
├── plan/
│   ├── DailyPlanService.ts       # 今日计划生成 + 三件事分配
│   ├── WeeklyPlanService.ts       # 周计划生成 + 每日分配
│   └── MonthlyPlanService.ts      # 月计划生成 + 里程碑对齐
│
├── reminder/
│   ├── ReminderService.ts         # 提醒规则 CRUD
│   ├── ReminderScheduler.ts       # 定时轮询调度（每分钟）
│   ├── ReminderSender.ts          # 实际发送（企业微信/站内）
│   └── ReminderLogService.ts      # 提醒日志记录
│
├── reward/
│   ├── RewardService.ts           # 奖励定义 + 积分计算
│   ├── AchievementService.ts       # 成就检测 + 解锁
│   └── PointsService.ts            # 积分增减 + 余额查询
│
├── review/
│   ├── ReviewService.ts            # 复盘报告生成
│   ├── WeeklyReviewService.ts      # 周复盘 + AI 洞察
│   ├── MonthlyReviewService.ts     # 月复盘
│   └── QuarterlyReviewService.ts    # 季度复盘
│
└── ai/
    ├── AIService.ts               # 百炼统一调用封装
    ├── PromptManager.ts           # Prompt 模板管理
    └── AIModel.ts                 # 模型切换抽象
```

### 4.2 Service 依赖关系

```
AuthService
  └─ ProfileService
       ├─ OnboardingService
       ├─ TimePreferenceService
       └─ AIService (生成画像)

GoalService
  ├─ MilestoneService
  └─ AIService (目标拆解)

TaskService
  ├─ TaskRescheduleService → DebtTaskService
  └─ AIService (任务推荐)

DailyPlanService
  ├─ TaskService
  ├─ AIService (三件事生成)
  └─ ReminderService (自动创建提醒)

WeeklyPlanService / MonthlyPlanService
  ├─ GoalService
  ├─ TaskService
  └─ AIService (计划生成)

ReminderScheduler (定时触发)
  ├─ ReminderService
  └─ ReminderSender → WechatService

ReviewService
  ├─ TaskService
  ├─ DailyPlanService
  └─ AIService (AI 复盘洞察)

AchievementService / PointsService
  └─ Triggered by TaskService (任务完成时)
```

---

## 5. API 设计

### 5.1 RESTful 规范

```
Base URL: /api/v1

统一响应格式：
{
  "code": 200,
  "message": "success",
  "data": { ... }
}

错误格式：
{
  "code": 40001,
  "message": "验证码已过期",
  "data": null
}
```

### 5.2 API 路由清单

#### 认证 (auth)

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/v1/auth/send-code` | 发送手机验证码 |
| POST | `/api/v1/auth/verify` | 验证验证码 + 登录/注册 |
| POST | `/api/v1/auth/logout` | 登出 |
| GET | `/api/v1/auth/me` | 获取当前用户信息 |

#### 用户 (users)

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/users/me` | 获取个人信息 |
| PATCH | `/api/v1/users/me` | 更新个人信息 |
| GET | `/api/v1/users/profile` | 获取用户画像 |
| POST | `/api/v1/users/profile` | 创建/更新画像 |
| GET | `/api/v1/users/time-preferences` | 获取时间偏好 |
| PUT | `/api/v1/users/time-preferences` | 更新时间偏好 |
| POST | `/api/v1/users/onboarding/complete` | 标记建档完成 |

#### 目标 (goals)

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/goals` | 获取目标列表（支持 type 过滤） |
| POST | `/api/v1/goals` | 创建目标 |
| GET | `/api/v1/goals/:id` | 获取目标详情（含下级） |
| PATCH | `/api/v1/goals/:id` | 更新目标 |
| DELETE | `/api/v1/goals/:id` | 删除目标 |
| POST | `/api/v1/goals/:id/decompose` | AI 拆解目标（生成下级） |
| GET | `/api/v1/goals/:id/milestones` | 获取里程碑列表 |
| POST | `/api/v1/goals/:id/milestones` | 添加里程碑 |
| PATCH | `/api/v1/milestones/:id` | 更新里程碑 |
| GET | `/api/v1/goals/map` | 获取成长地图（全量目标树） |

#### 任务 (tasks)

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/tasks` | 获取任务列表（支持过滤） |
| POST | `/api/v1/tasks` | 创建任务 |
| GET | `/api/v1/tasks/:id` | 获取任务详情 |
| PATCH | `/api/v1/tasks/:id` | 更新任务 |
| POST | `/api/v1/tasks/:id/complete` | 完成任务 |
| POST | `/api/v1/tasks/:id/defer` | 延期任务 |
| POST | `/api/v1/tasks/:id/reschedule` | 改期任务 |
| POST | `/api/v1/tasks/:id/downgrade` | 降级任务 |
| GET | `/api/v1/tasks/debt` | 获取清债任务列表 |
| POST | `/api/v1/tasks/debt/clear` | 一键清债 |

#### 计划 (plans)

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/plans/daily` | 获取今日计划（date 可选） |
| POST | `/api/v1/plans/daily/generate` | AI 生成今日三件事 |
| PATCH | `/api/v1/plans/daily/:id` | 更新今日计划 |
| GET | `/api/v1/plans/weekly` | 获取周计划 |
| POST | `/api/v1/plans/weekly/generate` | AI 生成周计划 |
| GET | `/api/v1/plans/monthly` | 获取月计划 |
| POST | `/api/v1/plans/monthly/generate` | AI 生成月计划 |

#### 提醒 (reminders)

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/reminders` | 获取提醒列表 |
| POST | `/api/v1/reminders` | 创建提醒规则 |
| PATCH | `/api/v1/reminders/:id` | 更新提醒规则 |
| DELETE | `/api/v1/reminders/:id` | 删除提醒 |
| GET | `/api/v1/reminders/logs` | 获取提醒历史 |
| POST | `/api/v1/reminders/bind-wechat` | 绑定企业微信 webhook |

#### 奖励 (rewards)

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/rewards` | 获取奖励列表 |
| POST | `/api/v1/rewards/:id/redeem` | 兑换奖励 |
| GET | `/api/v1/rewards/points` | 获取积分余额 |
| GET | `/api/v1/rewards/achievements` | 获取成就列表（含进度） |
| GET | `/api/v1/rewards/history` | 获取积分/奖励历史 |

#### 复盘 (reviews)

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/reviews/weekly` | 获取周复盘 |
| GET | `/api/v1/reviews/monthly` | 获取月复盘 |
| GET | `/api/v1/reviews/quarterly` | 获取季度复盘 |
| POST | `/api/v1/reviews/generate` | AI 生成复盘报告 |

#### AI (ai)

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/v1/ai/generate-daily-plan` | AI 生成今日三件事（显式调用） |
| POST | `/api/v1/ai/generate-profile` | AI 生成用户画像 |
| POST | `/api/v1/ai/suggest-task` | AI 推荐任务 |
| GET | `/api/v1/ai/logs` | 获取 AI 生成历史 |

#### 配置 (config)

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/config/:key` | 获取用户配置 |
| PUT | `/api/v1/config/:key` | 更新用户配置 |

---

## 6. 项目目录结构

```
personal-assistant/
├── .output/                    # 产品设计产物（规则自动输出）
│   ├── PRD.md
│   ├── competitive-research.md
│   ├── reference-options.md
│   └── plan.md                 # 开发进度跟踪
│
├── SPEC.md                     # 架构规格文档（本文档）
│
├── data/                       # SQLite 数据库文件
│   └── app.db
│
├── server/
│   ├── api/                    # API 路由层（Nuxt Server Routes）
│   │   ├── v1/
│   │   │   ├── auth/
│   │   │   │   ├── send-code.post.ts
│   │   │   │   ├── verify.post.ts
│   │   │   │   ├── logout.post.ts
│   │   │   │   └── me.get.ts
│   │   │   ├── users/
│   │   │   │   ├── me.get.ts
│   │   │   │   ├── me.patch.ts
│   │   │   │   ├── profile.ts          # GET + POST
│   │   │   │   ├── time-preferences.ts # GET + PUT
│   │   │   │   └── onboarding/
│   │   │   │       └── complete.post.ts
│   │   │   ├── goals/
│   │   │   │   ├── index.ts            # GET + POST
│   │   │   │   ├── [id].get.ts
│   │   │   │   ├── [id].patch.ts
│   │   │   │   ├── [id].delete.ts
│   │   │   │   ├── [id]/decompose.post.ts
│   │   │   │   ├── [id]/milestones.ts  # GET + POST
│   │   │   │   ├── map.get.ts          # 成长地图
│   │   │   │   └── milestones/
│   │   │   │       └── [id].patch.ts
│   │   │   ├── tasks/
│   │   │   │   ├── index.ts            # GET + POST
│   │   │   │   ├── [id].get.ts
│   │   │   │   ├── [id].patch.ts
│   │   │   │   ├── [id]/complete.post.ts
│   │   │   │   ├── [id]/defer.post.ts
│   │   │   │   ├── [id]/reschedule.post.ts
│   │   │   │   ├── [id]/downgrade.post.ts
│   │   │   │   └── debt/
│   │   │   │       ├── index.get.ts
│   │   │   │       └── clear.post.ts
│   │   │   ├── plans/
│   │   │   │   ├── daily/
│   │   │   │   │   ├── index.get.ts
│   │   │   │   │   ├── generate.post.ts
│   │   │   │   │   └── [id].patch.ts
│   │   │   │   ├── weekly/
│   │   │   │   │   ├── index.get.ts
│   │   │   │   │   └── generate.post.ts
│   │   │   │   └── monthly/
│   │   │   │       ├── index.get.ts
│   │   │   │       └── generate.post.ts
│   │   │   ├── reminders/
│   │   │   │   ├── index.ts            # GET + POST
│   │   │   │   ├── [id].patch.ts
│   │   │   │   ├── [id].delete.ts
│   │   │   │   ├── logs.get.ts
│   │   │   │   └── bind-wechat.post.ts
│   │   │   ├── rewards/
│   │   │   │   ├── index.get.ts
│   │   │   │   ├── points.get.ts
│   │   │   │   ├── achievements.get.ts
│   │   │   │   ├── history.get.ts
│   │   │   │   └── [id]/redeem.post.ts
│   │   │   ├── reviews/
│   │   │   │   ├── weekly.get.ts
│   │   │   │   ├── monthly.get.ts
│   │   │   │   ├── quarterly.get.ts
│   │   │   │   └── generate.post.ts
│   │   │   ├── ai/
│   │   │   │   ├── generate-daily-plan.post.ts
│   │   │   │   ├── generate-profile.post.ts
│   │   │   │   ├── suggest-task.post.ts
│   │   │   │   └── logs.get.ts
│   │   │   └── config/
│   │   │       └── [key].ts            # GET + PUT
│   │   │
│   │   └── _middleware/
│   │       └── auth.ts                 # 全局鉴权中间件
│   │
│   ├── services/                       # 业务逻辑层
│   │   ├── auth/
│   │   │   ├── AuthService.ts
│   │   │   └── WechatService.ts
│   │   ├── user/
│   │   │   ├── ProfileService.ts
│   │   │   ├── TimePreferenceService.ts
│   │   │   └── OnboardingService.ts
│   │   ├── goal/
│   │   │   ├── GoalService.ts
│   │   │   ├── MilestoneService.ts
│   │   │   └── GoalDecomposeService.ts
│   │   ├── task/
│   │   │   ├── TaskService.ts
│   │   │   ├── TaskRescheduleService.ts
│   │   │   ├── DebtTaskService.ts
│   │   │   └── TaskSuggestionService.ts
│   │   ├── plan/
│   │   │   ├── DailyPlanService.ts
│   │   │   ├── WeeklyPlanService.ts
│   │   │   └── MonthlyPlanService.ts
│   │   ├── reminder/
│   │   │   ├── ReminderService.ts
│   │   │   ├── ReminderScheduler.ts
│   │   │   ├── ReminderSender.ts
│   │   │   └── ReminderLogService.ts
│   │   ├── reward/
│   │   │   ├── RewardService.ts
│   │   │   ├── AchievementService.ts
│   │   │   └── PointsService.ts
│   │   ├── review/
│   │   │   ├── ReviewService.ts
│   │   │   ├── WeeklyReviewService.ts
│   │   │   ├── MonthlyReviewService.ts
│   │   │   └── QuarterlyReviewService.ts
│   │   └── ai/
│   │       ├── AIService.ts
│   │       ├── PromptManager.ts
│   │       └── AIModel.ts
│   │
│   ├── repositories/                   # 数据访问层
│   │   ├── BaseRepository.ts
│   │   ├── UserRepository.ts
│   │   ├── ProfileRepository.ts
│   │   ├── GoalRepository.ts
│   │   ├── MilestoneRepository.ts
│   │   ├── TaskRepository.ts
│   │   ├── PlanRepository.ts
│   │   ├── ReminderRepository.ts
│   │   ├── RewardRepository.ts
│   │   ├── ReviewRepository.ts
│   │   └── AIModelRepository.ts
│   │
│   ├── db/
│   │   ├── index.ts                    # 数据库连接
│   │   ├── schema.ts                   # 表结构定义
│   │   └── migrations/                # 迁移脚本
│   │       └── 001_initial_schema.sql
│   │
│   ├── utils/
│   │   ├── response.ts                 # 统一响应格式
│   │   ├── errors.ts                  # 业务错误类
│   │   ├── id.ts                       # UUID 生成
│   │   ├── date.ts                     # 日期工具
│   │   └── validation.ts              # Zod Schema 验证
│   │
│   └── plugins/
│       └── scheduler.ts                # Nuxt 插件：定时任务（提醒轮询）
│
├── app/
│   ├── pages/                          # Nuxt Pages（路由）
│   │   ├── index.vue                   # 首页
│   │   ├── login.vue
│   │   ├── verify.vue
│   │   ├── welcome.vue
│   │   ├── onboarding/
│   │   │   ├── index.vue               # 重定向到 step-1
│   │   │   ├── step-1.vue
│   │   │   ├── step-2.vue
│   │   │   ├── step-3.vue
│   │   │   ├── step-4.vue
│   │   │   └── step-5.vue
│   │   ├── map.vue
│   │   ├── today/
│   │   │   ├── index.vue
│   │   │   └── report.vue
│   │   ├── week/
│   │   │   ├── index.vue
│   │   │   ├── [date].vue
│   │   │   └── edit.vue
│   │   ├── month.vue
│   │   ├── tasks/
│   │   │   ├── index.vue
│   │   │   ├── [id].vue
│   │   │   ├── new.vue
│   │   │   └── reschedule.vue
│   │   ├── debt/
│   │   │   ├── index.vue
│   │   │   └── clear.vue
│   │   ├── reminders/
│   │   │   ├── index.vue
│   │   │   ├── schedule.vue
│   │   │   └── history.vue
│   │   ├── rewards/
│   │   │   ├── index.vue
│   │   │   ├── store.vue
│   │   │   └── achievements.vue
│   │   ├── reviews/
│   │   │   ├── index.vue
│   │   │   ├── weekly.vue
│   │   │   ├── monthly.vue
│   │   │   └── quarterly.vue
│   │   ├── report.vue
│   │   └── settings/
│   │       ├── index.vue
│   │       ├── profile.vue
│   │       ├── preferences.vue
│   │       ├── channels.vue
│   │       └── ai.vue
│   │
│   ├── components/                    # Vue 组件
│   │   ├── ui/                         # shadcn/ui 组件
│   │   │   ├── button.vue
│   │   │   ├── card.vue
│   │   │   ├── dialog.vue
│   │   │   ├── input.vue
│   │   │   ├── select.vue
│   │   │   ├── switch.vue
│   │   │   ├── badge.vue
│   │   │   ├── progress.vue
│   │   │   ├── calendar.vue
│   │   │   └── ...
│   │   │
│   │   ├── auth/
│   │   │   ├── PhoneInput.vue
│   │   │   └── CodeInput.vue
│   │   │
│   │   ├── onboarding/
│   │   │   ├── StepIndicator.vue
│   │   │   ├── GrowthGoalInput.vue
│   │   │   ├── PainPointsInput.vue
│   │   │   └── TimeSlotsPicker.vue
│   │   │
│   │   ├── goals/
│   │   │   ├── GoalCard.vue
│   │   │   ├── GoalTree.vue
│   │   │   ├── MilestoneList.vue
│   │   │   └── GrowthMap.vue           # 成长地图可视化
│   │   │
│   │   ├── tasks/
│   │   │   ├── TaskCard.vue
│   │   │   ├── TaskList.vue
│   │   │   ├── TaskPriority.vue
│   │   │   ├── TaskStatus.vue
│   │   │   ├── DeferModal.vue
│   │   │   └── TaskTimer.vue
│   │   │
│   │   ├── plans/
│   │   │   ├── DailyPlanCard.vue       # 三件事（必做/可做/保底）
│   │   │   ├── PlanGenerator.vue        # AI 生成按钮
│   │   │   ├── WeeklyCalendar.vue
│   │   │   └── MonthlyOverview.vue
│   │   │
│   │   ├── debt/
│   │   │   ├── DebtDashboard.vue
│   │   │   ├── DebtTaskList.vue
│   │   │   └── DebtClearingButton.vue
│   │   │
│   │   ├── reminders/
│   │   │   ├── ReminderCard.vue
│   │   │   ├── ReminderTimeline.vue
│   │   │   ├── WechatBind.vue
│   │   │   └── ReminderHistory.vue
│   │   │
│   │   ├── rewards/
│   │   │   ├── PointsDisplay.vue
│   │   │   ├── RewardCard.vue
│   │   │   ├── AchievementCard.vue
│   │   │   ├── BadgeDisplay.vue
│   │   │   └── StreakCalendar.vue
│   │   │
│   │   ├── reviews/
│   │   │   ├── WeeklyReviewCard.vue
│   │   │   ├── MonthlyReviewCard.vue
│   │   │   ├── ReviewChart.vue
│   │   │   └── AISummary.vue
│   │   │
│   │   ├── layout/
│   │   │   ├── AppHeader.vue
│   │   │   ├── BottomNav.vue            # 移动端底部导航
│   │   │   ├── Sidebar.vue              # PC 端侧边栏
│   │   │   ├── PageContainer.vue
│   │   │   └── LoadingScreen.vue
│   │   │
│   │   └── shared/
│   │       ├── ScoreRing.vue            # 圆环进度
│   │       ├── EnergyBar.vue            # 精力条
│   │       ├── DateRangePicker.vue
│   │       ├── EmptyState.vue
│   │       ├── ToastNotification.vue
│   │       └── AIPanel.vue              # AI 建议悬浮面板
│   │
│   ├── composables/
│   │   ├── useAuth.ts
│   │   ├── useGoals.ts
│   │   ├── useTasks.ts
│   │   ├── usePlans.ts
│   │   ├── useReminders.ts
│   │   ├── useRewards.ts
│   │   ├── useReviews.ts
│   │   ├── useAI.ts
│   │   └── useToast.ts
│   │
│   ├── stores/                          # Pinia 状态管理
│   │   ├── auth.ts
│   │   ├── profile.ts
│   │   ├── goals.ts
│   │   ├── tasks.ts
│   │   ├── plans.ts
│   │   ├── reminders.ts
│   │   ├── rewards.ts
│   │   └── reviews.ts
│   │
│   ├── layouts/
│   │   ├── default.vue                  # 主布局（含底部导航）
│   │   ├── auth.vue                     # 登录布局（无导航）
│   │   └── onboarding.vue               # 建档流程布局
│   │
│   ├── middleware/
│   │   ├── auth.ts                      # 鉴权守卫
│   │   ├── onboarding.ts                # 建档完成守卫
│   │   └── goal-access.ts               # 目标访问守卫
│   │
│   ├── types/
│   │   ├── api.ts                       # API 请求/响应类型
│   │   ├── user.ts
│   │   ├── goal.ts
│   │   ├── task.ts
│   │   ├── plan.ts
│   │   ├── reminder.ts
│   │   ├── reward.ts
│   │   └── review.ts
│   │
│   └── utils/
│       ├── format.ts                    # 格式化工具
│       ├── date.ts                      # 日期处理
│       └── score.ts                      # 积分/债务计算
│
├── public/
│   ├── icons/                           # 自定义 SVG 图标
│   └── images/                          # 静态图片
│
├── .env.example                         # 环境变量示例
├── nuxt.config.ts
├── tailwind.config.ts
├── package.json
├── tsconfig.json
└── README.md
```

---

## 7. MVP 边界

### 7.1 MVP 必须交付（v0.1）

**用户侧（最小可用闭环）：**
1. 手机号登录 + 验证码
2. 建档流程（5 步：基础信息 → 成长诉求 → 时间偏好 → 微信绑定 → 完成）
3. 成长地图（年目标 + 季目标展示）
4. 今日三件事（AI 生成必做/可做/保底，用户完成/延期/改期）
5. 任务 CRUD + 延期逻辑（延期 3 次触发清债模式）
6. 清债模式（债务任务集中展示 + 一键降级）
7. 站内提醒（提醒规则 CRUD + 提醒日志）
8. 企业微信 webhook 通知接入
9. 积分体系（完成任务获积分 + 积分历史）
10. 成就系统（预置 10 个成就 + 自动检测解锁）
11. 周复盘（AI 生成 + 数据可视化）
12. 基础设置（个人信息、时间偏好）

**技术侧：**
- SQLite 数据库 + 全套表结构
- 18 张表 + CRUD API
- AI 服务集成（百炼/通义千问）
- 定时提醒轮询（每分钟 cron）
- 前后端类型共享

### 7.2 MVP 暂不交付（后续迭代）

| 功能 | 原因 |
|------|------|
| 月/季度复盘 | 需要更完整的历史数据积累 |
| 成长报告页（综合数据大图） | v0.2 再做，需要更多数据点 |
| 周/月计划页（手动编辑） | MVP 只做 AI 生成 |
| 邮件提醒 | MVP 聚焦企业微信 |
| 短信验证码（自建） | MVP 使用第三方 SMS 服务 |
| 多语言 | MVP 仅中文 |
| PWA / 离线支持 | v0.2 |
| 数据导出 | v0.3 |
| 社交分享 | v0.3 |
| 团队/协作功能 | v0.4+ |

### 7.3 MVP 开发优先级

```
P0（必须，MVP 核心闭环）
├─ 登录流程（手机号+验证码）
├─ 建档流程 + AI 画像生成
├─ 目标体系（年/季目标 + 拆解）
├─ 今日三件事生成
├─ 任务完成/延期
└─ 提醒推送（站内+企业微信）

P1（重要，用户体验）
├─ 成长地图可视化
├─ 成就系统 + 积分体系
├─ 周复盘
├─ 任务详情页（降级/改期）
└─ 清债模式

P2（完善）
├─ 月计划
├─ 提醒历史
├─ 奖励商城
├─ 设置页完善
└─ 移动端底部导航优化
```

---

## 执行动作总结

以上 7 项内容已完整输出，覆盖：
- ✅ 系统架构（5 层 + 技术选型 + 关键决策）
- ✅ 页面结构树（14 个主页面 + 子页面 + 路由守卫）
- ✅ 数据表设计（20 张表 + ER 关系 + 完整 DDL）
- ✅ Service 拆分（17 个 Service 类 + 依赖关系图）
- ✅ API 设计（40+ 接口 + RESTful 规范 + 响应格式）
- ✅ 项目目录结构（Nuxt 3 + 全栈分层 + 文件组织）
- ✅ MVP 边界（P0/P1/P2 优先级 + 暂不做清单）

---

## 待确认问题

在进入 PRD 定稿（阶段 C）之前，请确认以下问题：

1. **百炼 API Key**：是否已有百炼账号和 API Key？需要配置 `DASHSCOPE_API_KEY` 环境变量。
2. **企业微信 Webhook**：是否已有企业微信群机器人 Webhook URL？提醒功能依赖此配置。
3. **短信验证码**：MVP 阶段打算用哪个短信服务商？（阿里云/腾讯云/容联云）还是先用测试验证码（固定码）？
4. **首次建档默认数据**：新用户首次登录后，成长地图是否需要预置示例目标（帮助用户理解产品）？
5. **清债触发阈值**：延期 3 次自动进入清债模式，这个阈值是否合适？（可配置）
6. **部署目标**：MVP 打算部署到哪里？（Vercel / Railway / 自有服务器 / 本地开发）

请逐一确认后，我们进入阶段 A（PRD 定稿 + 页面清单 + 数据契约确认）。