# 开发计划

> AI 节律成长助教 MVP — Nuxt 3 + TypeScript + Tailwind + shadcn/ui + SQLite + better-sqlite3 + 百炼

---

## 一、架构确认结论（已确认）

| 问题 | 结论 |
|------|------|
| 技术栈 | Nuxt 3 + Vue 3 + TypeScript + Tailwind + shadcn/ui + SQLite |
| AI 引擎 | 百炼（通义千问 Qwen-Max） |
| 登录方式 | 手机号 + 验证码 |
| 提醒渠道 | MVP：站内通知；企业微信 Webhook（可选，未配置时站内提醒正常） |
| 目标用户 | 个人用户（自律型） |
| 短信验证 | MVP 使用测试固定码 `123456` |
| 企微 Webhook | 暂不配置，MVP 先用站内通知 |
| 首次建档 | 预置示例目标（帮助用户理解产品） |
| 清债触发阈值 | 延期 **3 次** 触发清债模式（阈值可配置） |
| 部署方式 | 本地开发 |
| 启动命令 | `npm run dev`（前端） + `npx tsx server/plugins/scheduler.ts`（提醒调度） |

---

## 二、前端开发

### 基础设施

- [ ] 项目初始化（Nuxt 3 + TypeScript + Tailwind + shadcn/ui）
- [ ] 布局组件（AppHeader / BottomNav / Sidebar / PageContainer）
- [ ] Pinia Store 初始化（auth / profile / goals / tasks / plans / reminders / rewards / reviews）
- [ ] 路由守卫（auth.ts / onboarding.ts）
- [ ] API Service 封装（`app/services/api.ts`）
- [ ] 全局类型定义（`app/types/`）

### 页面清单

#### 1. 登录 / 验证码（`/login` + `/verify`）

- 功能：手机号输入 → 发送验证码 → 验证登录
- Mock 数据：手机号 `13800138000` + 固定验证码 `123456`
- 跳转：验证成功 → `/welcome`（首次）或 `/today`（已建档）

#### 2. 欢迎页（`/welcome`）

- 功能：展示用户欢迎语 + 快速了解产品价值 + 跳转建档
- Mock 数据：欢迎文案 + 功能介绍卡片

#### 3. 建档流程（`/onboarding/step-1` ~ `/onboarding/step-5`）

- 功能：基础信息 → 成长诉求 → 时间偏好 → 微信绑定 → 确认画像
- Mock 数据：预置用户画像示例（见建档 Step 5）
- 跳转：完成 → `/map`

#### 4. 成长地图（`/map`）

- 功能：年/季/月目标树状可视化 + 进度展示 + 快速添加
- Mock 数据：预置「成为高级前端工程师」年目标 + 3 个季度子目标
- 跳转：点击目标 → `/tasks` 或 `/today`

#### 5. 今日三件事（`/today`）

- 功能：展示必做/可做/保底三件事 + 完成/延期/改期 + AI 生成
- Mock 数据：今日 3 个任务（1 必做 + 1 可做 + 1 保底）
- 跳转：点击任务 → `/tasks/[id]`；完成 → `/today/report`

#### 6. 周计划（`/week`）

- 功能：本周目标 + 每日分配 + 进度追踪
- Mock 数据：本周 5 个任务（每天 1 个工作日 + 2 个周末）
- 跳转：点击日期 → `/week/[date]`

#### 7. 月计划（`/month`）

- 功能：月度里程碑 + 进度 + 与周计划对齐
- Mock 数据：当月 4 个里程碑

#### 8. 任务管理（`/tasks`）

- 功能：全部任务列表 + 筛选 + 新建 + 详情
- Mock 数据：任务列表（10 条，含各种状态）
- 跳转：点击任务 → `/tasks/[id]`；新建 → `/tasks/new`

#### 9. 清债模式（`/debt`）

- 功能：债务任务列表 + 一键清债（降级）
- Mock 数据：3 个逾期任务（债务分 10/20/15）
- 跳转：清债完成 → 任务降级到保底列表

#### 10. 提醒中心（`/reminders`）

- 功能：提醒规则列表 + 提醒历史 + 企业微信绑定
- Mock 数据：提醒规则（5 条）+ 历史记录（10 条）
- 跳转：绑定企微 → `/settings/channels`

#### 11. 奖励中心（`/rewards`）

- 功能：积分余额 + 成就墙 + 奖励商城
- Mock 数据：积分 350 + 成就（5/10 已解锁）+ 奖励列表（5 个）
- 跳转：兑换 → 积分扣除 + 领取成功

#### 12. 周复盘（`/reviews/weekly`）

- 功能：本周完成率 + AI 洞察 + 下周建议
- Mock 数据：本周完成率 75% + 洞察 + 建议
- 月/季度复盘类似

#### 13. 成长报告（`/report`）

- 功能：综合数据大图（完成率/连续天数/积分/成就）
- Mock 数据：环形图 + 成就徽章 + 积分曲线

#### 14. 设置页（`/settings`）

- 功能：个人信息 + 偏好设置 + 提醒渠道 + AI 偏好
- Mock 数据：配置项表单

### 前端验收

- [ ] 用户启动 `npm run dev` 验收通过（全部页面可交互，Mock 数据展示正常）

---

## 三、后端开发（前端验收通过后执行）

### 基础设施

- [ ] **Python 环境**：`python3`（Python 3.13.12，用户已确认）
- [ ] 数据库初始化（SQLite + better-sqlite3 + 建表脚本）
- [ ] JWT 鉴权中间件
- [ ] 统一响应格式 + 错误处理
- [ ] 百炼 AI 服务集成

### 功能清单（按依赖顺序）

| 序号 | 一句话描述 | 对应页面 / 测试入口 | 依赖 | 状态 |
|------|------------|---------------------|------|------|
| B0 | 服务启动 + 健康检查 | `localhost:8000/health` | 无 | 已完成 |
| B1 | 手机号+验证码登录 | `/login` → 输入手机号 → 收到验证码 → 登录 | B0 | 已完成 |
| B2 | 完成建档流程 + 生成用户画像 | `/onboarding` → 提交 → 跳转成长地图 | B1 | 已完成 |
| B3 | 年/季/月目标 CRUD + AI 目标拆解 | `/growth` → 添加目标 → AI 拆解子目标 | B1 | 已完成 |

### B3 分层实现思路（feature-plan skill）

> 分层实现思路由 feature-plan skill 生成，用户确认后动工。

#### 功能目标
用户可以在成长页面创建、查看、编辑年/季/月目标，并一键让 AI 自动把大目标拆解成季度/月度的子目标。

#### 预计涉及文件

- 新建：`backend/src/services/ai_service.py`（AI 调用封装）
- 修改：`backend/src/db/models.py`（新增 `aiml_log` 表）
- 修改：`backend/src/api/routes/goals.py`（新增 AI 拆解接口）
- 前端：GrowthPage.vue（接入真实后端，替换 Mock）

#### 分层实现思路

- [ ] **层 1：Pydantic 模型** — 定义 AI 目标拆解的请求/响应结构，产出 `GoalBreakdownRequest`、`GoalBreakdownResponse`
- [ ] **层 2：ORM 表** — 新增 `AIMLLog` 表，记录 AI 调用日志（goal_id、input、output、model、cost）
- [ ] **层 3：Repository** — 补充 AI 日志读写，本功能目标读写复用现有 GoalRepository
- [ ] **层 4：Service** — 封装百炼 API，构建目标拆解 Prompt，产出 `AIService.breakdown_goal()`
- [ ] **层 5：API 路由** — 暴露 `POST /api/v1/goals/{id}/breakdown`，产出路由注册
- [ ] **层 6：前端联调** — GrowthPage.vue 接入真实后端，替换 Mock 数据

#### 用户测试思路

- 测试入口：`/growth` 页面
- 触发方式：点击「AI 拆解」按钮或新建目标后触发
- 成功表现：AI 返回子目标列表，页面渲染季度/月度子目标
- 排查重点：后端日志（百炼 API 返回）、前端网络面板（接口响应）

#### B4 验收

- [ ] 用户测试通过（本人执行后勾选）

### B4 分层实现思路（feature-plan skill）

> 分层实现思路由 feature-plan skill 生成，用户确认后动工。

#### 功能目标
用户在任务中心可以新建、完成、延期任务；延期 3 次后任务自动降级为保底（清债模式）。

#### 预计涉及文件

- 修改：`backend/src/models/task.py`（补充请求/响应字段）
- 修改：`backend/src/api/routes/tasks.py`（已有接口，本功能补充字段语义和清债逻辑）
- 前端：TaskListPage.vue（接入真实后端，替换 Mock）

#### 分层实现思路

- [ ] **层 1：Pydantic 模型** — 任务创建/更新/响应模型字段完整化（due_date、due_time、reschedule_count）
- [ ] **层 2：ORM** — 已有 Task 表，本功能无需新建表
- [ ] **层 3：Repository** — 已有 TaskRepository，本功能补充按日期查询、逾期查询
- [ ] **层 4：Service** — 清债判断逻辑（延期 3 次自动 type=fallback）、完成加分逻辑
- [ ] **层 5：API 路由** — 补充 `POST /tasks/{id}/reschedule`（已有）、`POST /tasks/{id}/complete`（已有）
- [ ] **层 6：前端联调** — TaskListPage.vue 从 Pinia store 拉取真实数据，接入完成/延期操作

#### 用户测试思路

- 测试入口：`/tasks` 页面
- 触发方式：新建任务 → 完成任务 → 延期任务（3 次后检查是否降级）
- 成功表现：任务状态正确流转，延期 3 次后 type 变为 fallback
- 排查重点：后端 tasks 表 status/type 字段、前端 Store 状态

#### B4 验收

- [ ] 用户测试通过（本人执行后勾选）

| B4 | 任务 CRUD + 状态流转 + 延期/清债 | `/tasks` → 新建/完成/延期 | B1 | 已完成 |
| B5 | 今日三件事 AI 生成 + 每日计划管理 | `/home` → 一键生成 → 查看三件事 | B4 | 已完成 |

### B5 分层实现思路（feature-plan skill）

> 分层实现思路由 feature-plan skill 生成，用户确认后动工。

#### 功能目标
用户点击「一键生成今日三件事」，AI 根据用户目标和个人画像，生成 3 个任务（必做 1 + 可做 1 + 保底 1），并自动写入任务列表。

#### 预计涉及文件

- 新建：`backend/src/services/today_service.py`（今日任务生成逻辑）
- 修改：`backend/src/services/ai_service.py`（新增今日任务生成 Prompt）
- 修改：`backend/src/api/routes/tasks.py`（新增 `POST /tasks/today/generate` 接口）
- 前端：HomePage.vue（新增「AI 生成今日任务」按钮）

#### 分层实现思路

- [ ] **层 1：Pydantic 模型** — `TodayGenerateResponse`（必做/可做/保底各 1 个任务）
- [ ] **层 2：ORM** — 无需新建（复用 Task 表）
- [ ] **层 3：Repository** — 复用 TaskRepository，补充按日期查询今日任务
- [ ] **层 4：Service** — 构建 Prompt（用户画像 + 目标 → 生成 3 个任务），调用 AI，返回任务列表
- [ ] **层 5：API 路由** — `POST /api/v1/tasks/today/generate`，批量创建任务
- [ ] **层 6：前端联调** — HomePage.vue 新增「AI 生成」按钮，点击后显示 loading，生成后刷新今日任务列表

#### 用户测试思路

- 测试入口：`/home` 页面
- 触发方式：点击「AI 生成今日三件事」按钮
- 成功表现：页面刷新后显示 3 个任务（必做/可做/保底各 1 个）
- 排查重点：百炼 API 日志、AI Prompt 构造结果

#### B5 验收

- [ ] 用户测试通过（本人执行后勾选）

| B6 | 周/月计划 AI 生成 + 计划管理 | `/week` + `/month` → 一键生成 | B5 | 已完成 |
| B7 | 提醒规则 CRUD + 定时轮询 + 企微推送 | `/reminders` → 添加提醒 → 收到通知 | B6 | 已完成 |
| B8 | 积分体系 + 成就自动检测 + 奖励兑换 | `/rewards` → 完成积分/成就/兑换 | B7 | 已完成 |
| B9 | 周/月/季度复盘 AI 生成 | `/reviews/weekly` → 生成复盘报告 | B8 | 已完成 |
| B10 | 企业微信 Webhook 绑定与通知 | `/settings/channels` → 绑定企微 | B7 | 已完成 |

> **分层实现思路**：开发每个功能前，触发 `feature-plan skill` 生成分层实现思路，用户确认后再动工。

### 后端验收

- [ ] 用户整体验收通过

---

## 四、交付

- [ ] 输出 `.output/startup.md`（环境要求、启动命令、默认配置）
- [ ] 用户确认项目可正常运行

---

## 执行动作总结

1. ✅ `.env.example` 百炼配置模板已创建
2. ✅ 6 个架构决策问题已全部确认
3. ✅ `.output/plan.md` 已创建（包含前后端完整清单）
4. ✅ SPEC.md 已保存（架构规范文档）

---

## 待确认问题

以上 7 项内容（架构说明 / 页面结构 / 数据表 / Service 拆分 / API 设计 / 目录结构 / MVP 边界）已在 SPEC.md 中完整输出。

请确认以下最终问题：

**A. 百炼 API Key**：是否已有百炼账号？需要前往 [百炼控制台](https://bailian.console.aliyun.com/) 创建 API Key 后填入 `.env`。

**B. Python 指令**：在本地开发环境中，用哪条命令调用 Python 3.11+？（`python` / `python3` / `python3.11`）

确认后，我们将进入 **前端开发阶段**：先初始化 Nuxt 3 项目，搭建基础设施（路由/布局/Store/API Service），再按页面清单逐页开发 Mock 版本，用户验收满意后再进入后端开发。