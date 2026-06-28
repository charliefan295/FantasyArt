# PromptCanvas - AI 生图工作室

「模板引导 + LLM 润色 + 迭代精修」的 AI 生图 Web 应用。

## 技术栈

- **前端**: Next.js 14 (App Router) + TypeScript + Tailwind CSS + Zustand + TanStack Query
- **后端**: FastAPI (Python 3.12) + WebSocket
- **LLM**: LiteLLM 统一接口
- **生图**: 适配器模式 (DALL-E / Stable Diffusion / Stub)
- **数据库**: PostgreSQL
- **缓存/队列**: Redis + Celery

## 快速启动

### 前置要求

- Docker & Docker Compose
- Node.js 20+ (本地开发)
- Python 3.12+ (本地开发)

### Docker Compose 一键启动

```bash
# 复制环境变量
cp .env.example .env
# 编辑 .env 填入你的 API Key

# 启动所有服务
docker compose up -d

# 导入种子数据
docker compose exec backend python run_seed.py
```

### 访问地址

- 前端: http://localhost:3000
- 后端 API: http://localhost:8000
- API 文档: http://localhost:8000/docs
- MinIO 控制台: http://localhost:9001 (minioadmin / minioadmin)

## 本地开发

### 后端

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### 前端

```bash
cd frontend
npm install
npm run dev
```

### 导入模板数据

```bash
cd backend
python run_seed.py
```

## 项目结构

```
promptcanvas/
├── frontend/                    # Next.js 前端
│   └── src/
│       ├── app/                 # App Router 页面
│       ├── components/          # React 组件
│       ├── hooks/               # 自定义 Hooks
│       ├── store/               # Zustand 状态
│       └── lib/                 # 工具库
├── backend/                     # FastAPI 后端
│   └── app/
│       ├── api/                 # REST + WebSocket 端点
│       ├── engines/             # 润色 & 整合引擎
│       ├── adapters/            # 生图适配器
│       ├── models/              # SQLAlchemy 模型
│       ├── schemas/             # Pydantic 模式
│       ├── orchestrator/        # 会话编排器
│       └── tasks/               # Celery 任务
└── docker-compose.yml           # 一键部署
```

## 创作流程

1. **选择模板** → 浏览内置模板（幻想艺术、动漫场景、电影摄影等）
2. **输入提示词** → 简单描述想要的图片
3. **AI 润色** → 系统自动补充缺失的维度（主体/风格/光影/色彩等）
4. **确认生成** → 确认或编辑润色结果，触发生图
5. **迭代修改** → 根据结果提交修改意见（改色/加元素/调风格...）
6. **保存完成** → 满意后保存下载

## 环境变量

| 变量 | 说明 | 默认值 |
|------|------|--------|
| `LLM_API_KEY` | LiteLLM API Key | - |
| `LLM_MODEL` | 润色主模型 | gpt-4o |
| `LLM_FAST_MODEL` | 维度检查快速模型 | gpt-4o-mini |
| `IMAGE_GEN_PROVIDER` | 生图 provider | stub |
| `OPENAI_API_KEY` | OpenAI API Key | - |
| `REPLICATE_API_TOKEN` | Replicate API Token | - |
