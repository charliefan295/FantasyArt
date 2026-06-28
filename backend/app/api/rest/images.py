"""图片 REST API"""
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import get_db
from app.models.iteration import Iteration

router = APIRouter(tags=["images"])


@router.get("/images/{iteration_id}")
async def get_image_meta(iteration_id: str, db: AsyncSession = Depends(get_db)):
    """获取图片元信息"""
    result = await db.execute(select(Iteration).where(Iteration.id == iteration_id))
    iteration = result.scalar_one_or_none()
    if not iteration or not iteration.image_url:
        raise HTTPException(status_code=404, detail="Image not found")

    return {
        "id": iteration.id,
        "url": iteration.image_url,
        "metadata": iteration.image_metadata,
        "iteration_number": iteration.iteration_number,
    }


@router.get("/images/{iteration_id}/download")
async def download_image(iteration_id: str, db: AsyncSession = Depends(get_db)):
    """下载图片（预签名 URL 重定向）"""
    result = await db.execute(select(Iteration).where(Iteration.id == iteration_id))
    iteration = result.scalar_one_or_none()
    if not iteration or not iteration.image_url:
        raise HTTPException(status_code=404, detail="Image not found")

    return RedirectResponse(url=iteration.image_url)
