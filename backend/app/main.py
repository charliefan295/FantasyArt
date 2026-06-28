"""FastAPI 应用入口（本地 SQLite 零依赖版本）"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.db import init_db
from app.api.rest.templates import router as templates_router
from app.api.rest.sessions import router as sessions_router
from app.api.rest.images import router as images_router
from app.api.ws.session_ws import router as ws_router
from app.static_frontend import router as frontend_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """启动时初始化数据库 + 导入种子数据"""
    await init_db()

    # 自动导入种子模板
    import asyncio as aio
    from app.seed import seed_templates
    try:
        await seed_templates()
    except Exception as e:
        print(f"[WARN] 种子数据导入警告: {e}")

    yield


app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    lifespan=lifespan,
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# REST API
app.include_router(templates_router, prefix="/api")
app.include_router(sessions_router, prefix="/api")
app.include_router(images_router, prefix="/api")

# WebSocket
app.include_router(ws_router)

# 前端 SPA（必须放在最后，因为 "/" 会匹配所有）
app.include_router(frontend_router)


@app.get("/api/health")
async def health_check():
    return {"status": "ok", "service": settings.app_name}
