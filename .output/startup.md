# 节律执行助手 — 启动指南

> AI 超能助手 MVP — Vue 3 + FastAPI + SQLite + 百炼

---

## 环境要求

| 项目 | 版本要求 |
|------|----------|
| Node.js | 18+ |
| Python | 3.11+ |
| npm / pip | 最新版 |

---

## 安装依赖

### 前端

```bash
cd frontend
npm install
```

### 后端

```bash
cd backend
cp .env.example .env
# 编辑 .env，填写 JWT_SECRET（必填）和 DASHSCOPE_API_KEY（AI 功能用）
python3 -m pip install -r requirements.txt
```

---

## 启动

### 前端（端口 3000）

```bash
cd frontend
npm run dev
# 访问 http://localhost:3000
```

### 后端（端口 8000）

```bash
cd backend
PYTHONPATH=.. python3 -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
# API 文档：http://localhost:8000/docs
```

---

## .env 配置说明

```env
# 必须填写
JWT_SECRET=your-super-secret-jwt-key-change-in-production

# AI 功能（百炼）
DASHSCOPE_API_KEY=your-dashscope-api-key  # 从 https://bailian.console.aliyun.com 获取
AI_MODEL=qwen-max

# 可选（已有默认值）
DATABASE_URL=sqlite+aiosqlite:///./app.db
HOST=0.0.0.0
PORT=8000
DEBUG=true
CORS_ORIGINS=["http://localhost:3000"]
```

---

## 默认配置

| 配置项 | 值 |
|--------|-----|
| 登录验证码（Mock） | `123456` |
| 必做任务积分 | 50 |
| 可做任务积分 | 20 |
| 保底任务积分 | 5 |
| 清债触发阈值 | 延期 3 次 |

---

## API 接口一览

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/v1/auth/send-code` | POST | 发送验证码 |
| `/api/v1/auth/verify` | POST | 验证码登录 |
| `/api/v1/users/me` | GET/PATCH | 当前用户 |
| `/api/v1/goals` | GET/POST | 目标 CRUD |
| `/api/v1/goals/{id}` | GET/PATCH/DELETE | 单个目标 |
| `/api/v1/goals/{id}/breakdown` | POST | AI 目标拆解 |
| `/api/v1/tasks` | GET/POST | 任务 CRUD |
| `/api/v1/tasks/{id}` | GET/PATCH/DELETE | 单个任务 |
| `/api/v1/tasks/{id}/complete` | POST | 完成任务 |
| `/api/v1/tasks/{id}/reschedule` | POST | 延期任务（3次降级） |
| `/api/v1/tasks/today/generate` | POST | AI 生成今日三件事 |
| `/api/v1/plans/generate` | POST | AI 生成周/月计划 |
| `/api/v1/reminders` | GET/POST | 提醒 CRUD |
| `/api/v1/reminders/{id}/send-test` | POST | 测试通知 |
| `/api/v1/rewards/balance` | GET | 积分余额 |
| `/api/v1/rewards/shop` | GET | 奖励商城 |
| `/api/v1/reviews/generate` | POST | AI 生成复盘 |
| `/api/v1/settings/wecom-webhook` | POST/DELETE | 企微 Webhook |
| `/health` | GET | 健康检查 |

---

## Mock 登录

- 手机号：任意 11 位数字
- 验证码：`123456`

---

## 项目结构

```
personal _assistant/
├── frontend/            Vue 3 + TypeScript + Tailwind
│   └── src/
│       ├── pages/       9 个页面
│       ├── components/  AppHeader, BottomNav
│       ├── stores/      Pinia 状态管理
│       ├── services/    axios API 封装
│       └── router/       路由 + 守卫
├── backend/             FastAPI + SQLite
│   └── src/
│       ├── api/routes/  8 个路由模块
│       ├── db/           ORM 模型 + 会话
│       ├── models/       Pydantic 模型
│       ├── repositories/ 数据访问层
│       └── services/     AI 服务 + 业务逻辑
└── pycore/              框架包（本地 PYTHONPATH 引入）
```
