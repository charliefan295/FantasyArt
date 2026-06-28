"""WebSocket 端点 - 会话创作流程（简化版，无需 Redis）"""
import logging
from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.config import settings
from app.orchestrator.session_manager import SessionOrchestrator, active_connections
from app.adapters.image_gen.stub import StubAdapter
from app.adapters.image_gen.dalle import DalleAdapter

logger = logging.getLogger(__name__)
router = APIRouter()


def _get_image_adapter():
    """根据配置获取生图适配器"""
    provider = settings.image_gen_provider
    if provider == "dalle" and settings.openai_api_key:
        return DalleAdapter()
    return StubAdapter()


@router.websocket("/ws/session/{session_id}")
async def session_websocket(websocket: WebSocket, session_id: str):
    """WebSocket 端点：管理单个创作会话的完整生命周期"""
    await websocket.accept()
    logger.info(f"WebSocket 连接已建立: session={session_id}")

    adapter = _get_image_adapter()
    orchestrator = SessionOrchestrator(
        session_id=session_id,
        websocket=websocket,
        image_adapter=adapter,
    )

    active_connections[session_id] = websocket

    try:
        await websocket.send_json({
            "type": "connected",
            "session_id": session_id,
            "provider": settings.image_gen_provider,
        })

        while True:
            raw = await websocket.receive_json()
            await orchestrator.handle_message(raw)

    except WebSocketDisconnect:
        logger.info(f"WebSocket 断开: session={session_id}")
    except Exception as e:
        logger.error(f"WebSocket 异常 [{session_id}]: {e}")
        try:
            await websocket.send_json({"type": "error", "code": "INTERNAL", "message": str(e)})
        except Exception:
            pass
    finally:
        active_connections.pop(session_id, None)
