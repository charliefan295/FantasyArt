"""会话编排器 (SessionOrchestrator)

管理 WebSocket 生命周期，协调润色 → 生图 → 修改迭代的完整流程。
"""
import json
import logging
from typing import Optional
from fastapi import WebSocket

from app.config import settings
from app.engines.polish import polish_engine
from app.engines.integration import integration_engine
from app.adapters.image_gen.base import ImageGenAdapter

logger = logging.getLogger(__name__)

# 活跃的 WebSocket 连接池
active_connections: dict[str, WebSocket] = {}


class SessionOrchestrator:
    """会话编排器"""

    def __init__(self, session_id: str, websocket: WebSocket, image_adapter: ImageGenAdapter):
        self.session_id = session_id
        self.websocket = websocket
        self.image_adapter = image_adapter
        self.current_prompt: Optional[str] = None  # 当前 integrated_prompt
        self.system_prompt: str = ""
        self.style_guide: str = ""
        self.iteration_number: int = 0

    async def send_message(self, msg_type: str, payload: dict):
        """发送 WebSocket 消息"""
        try:
            await self.websocket.send_json({"type": msg_type, **payload})
        except Exception as e:
            logger.error(f"发送消息失败 [{self.session_id}]: {e}")

    async def handle_message(self, raw: dict):
        """处理客户端消息"""
        msg_type = raw.get("type", "")
        payload = raw.get("payload", {})

        if msg_type == "polish_prompt":
            await self._handle_polish(payload)
        elif msg_type == "confirm_polish":
            await self._handle_confirm(payload)
        elif msg_type == "generate_image":
            await self._handle_generate(payload)
        elif msg_type == "modify":
            await self._handle_modify(payload)
        elif msg_type == "accept_result":
            await self._handle_accept(payload)
        elif msg_type == "set_template":
            await self._handle_set_template(payload)
        else:
            await self.send_message("error", {"code": "UNKNOWN_TYPE", "message": f"未知消息类型: {msg_type}"})

    async def _handle_set_template(self, payload: dict):
        """设置模板信息"""
        self.system_prompt = payload.get("system_prompt", "")
        self.style_guide = payload.get("style_guide", "")
        logger.info(f"[{self.session_id}] 模板已设置")

    async def _handle_polish(self, payload: dict):
        """处理润色请求"""
        raw_prompt = payload.get("raw_prompt", "").strip()
        if not raw_prompt:
            await self.send_message("error", {"code": "EMPTY_PROMPT", "message": "提示词不能为空"})
            return

        await self.send_message("status", {"stage": "polishing", "message": "正在分析提示词..."})

        try:
            result = await polish_engine.polish(raw_prompt, self.style_guide)
            self.current_prompt = raw_prompt  # 暂存原始提示词

            await self.send_message("polish_result", {
                "polished_prompt": result.polished_prompt,
                "original_prompt": result.original_prompt,
                "changes_summary": result.changes_summary,
                "missing_dimensions": result.missing_dimensions,
            })
        except Exception as e:
            logger.error(f"润色失败: {e}")
            await self.send_message("error", {"code": "POLISH_FAILED", "message": str(e), "retryable": True})

    async def _handle_confirm(self, payload: dict):
        """处理润色确认"""
        polished = payload.get("polished_prompt", "")
        accepted = payload.get("accepted", True)

        if accepted:
            self.current_prompt = polished
            await self.send_message("status", {"stage": "ready", "message": "提示词已确认，可以开始生成图片"})
        else:
            await self.send_message("status", {"stage": "editing", "message": "请修改提示词"})

    async def _handle_generate(self, payload: dict):
        """处理生图请求"""
        if not self.current_prompt:
            await self.send_message("error", {"code": "NO_PROMPT", "message": "请先输入并确认提示词"})
            return

        self.iteration_number += 1
        await self.send_message("status", {
            "stage": "generating",
            "iteration": self.iteration_number,
            "message": f"正在生成图片 (第 {self.iteration_number} 次迭代)...",
        })

        try:
            overrides = payload.get("overrides", {})
            result = await self.image_adapter.generate(
                prompt=self.current_prompt,
                system_prompt=self.system_prompt,
                params=overrides,
            )

            if result.status.value == "completed":
                await self.send_message("generation_complete", {
                    "iteration_number": self.iteration_number,
                    "image_url": result.image_url,
                    "metadata": result.metadata,
                })
            elif result.status.value == "failed":
                await self.send_message("error", {
                    "code": "GENERATION_FAILED",
                    "message": result.error or "生图失败",
                    "retryable": True,
                })
            else:
                await self.send_message("generation_status", {
                    "status": result.status.value,
                    "job_id": result.job_id,
                    "estimated_seconds": result.estimated_seconds,
                })

        except Exception as e:
            logger.error(f"生图失败: {e}")
            await self.send_message("error", {"code": "GENERATION_ERROR", "message": str(e), "retryable": True})

    async def _handle_modify(self, payload: dict):
        """处理修改请求"""
        modification = payload.get("modification_request", "").strip()
        if not modification:
            await self.send_message("error", {"code": "EMPTY_MODIFICATION", "message": "修改意见不能为空"})
            return

        if not self.current_prompt:
            await self.send_message("error", {"code": "NO_PROMPT", "message": "没有可修改的提示词"})
            return

        await self.send_message("status", {"stage": "integrating", "message": "正在分析修改意见..."})

        try:
            result = await integration_engine.integrate(
                modification=modification,
                current_prompt=self.current_prompt,
                system_prompt=self.system_prompt,
                style_guide=self.style_guide,
            )

            # 展示整合结果给用户
            await self.send_message("integration_result", {
                "integrated_prompt": result.integrated_prompt,
                "changes": [c.model_dump() for c in result.changes],
            })

            # 更新当前提示词并自动触发生图
            self.current_prompt = result.integrated_prompt
            self.iteration_number += 1

            await self.send_message("status", {
                "stage": "generating",
                "iteration": self.iteration_number,
                "message": f"修改已整合，正在生成图片 (第 {self.iteration_number} 次迭代)...",
            })

            gen_result = await self.image_adapter.generate(
                prompt=self.current_prompt,
                system_prompt=self.system_prompt,
            )

            if gen_result.status.value == "completed":
                await self.send_message("generation_complete", {
                    "iteration_number": self.iteration_number,
                    "image_url": gen_result.image_url,
                    "metadata": gen_result.metadata,
                })
            else:
                await self.send_message("error", {
                    "code": "GENERATION_FAILED",
                    "message": gen_result.error or "生图失败",
                    "retryable": True,
                })

        except Exception as e:
            logger.error(f"修改处理失败: {e}")
            await self.send_message("error", {"code": "MODIFY_FAILED", "message": str(e), "retryable": True})

    async def _handle_accept(self, payload: dict):
        """接受最终结果"""
        iteration = payload.get("iteration_number", self.iteration_number)
        await self.send_message("status", {
            "stage": "completed",
            "iteration": iteration,
            "message": "图片已接受！",
        })
