# 节律执行助手 - Backend

> AI 超能助手后端服务，基于 FastAPI + SQLite + 百炼。

## 启动

```bash
cd backend
cp .env.example .env
# 填写 .env 中的配置（至少 JWT_SECRET）
python3 -m pip install -r requirements.txt
PYTHONPATH=.. python3 -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

API 文档：http://localhost:8000/docs

## 目录结构

```
backend/
├── config/          # TOML 配置文件
├── src/
│   ├── main.py     # 应用入口
│   ├── api/        # 路由层
│   ├── db/         # 数据库会话和模型
│   ├── models/     # Pydantic 请求/响应模型
│   ├── repositories/  # 数据访问层
│   └── services/   # 业务逻辑层
└── .env
```

## 接口前缀

所有 API 前缀：`/api/v1`
