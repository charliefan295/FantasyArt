"""会话 REST API"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from app.db import get_db
from app.models.session import Session
from app.models.template import Template
from app.models.iteration import Iteration
from app.schemas.session import SessionCreate, SessionResponse, SessionListResponse
from app.schemas.iteration import IterationResponse, IterationListResponse

router = APIRouter(tags=["sessions"])


@router.post("/sessions", response_model=SessionResponse, status_code=201)
async def create_session(body: SessionCreate, db: AsyncSession = Depends(get_db)):
    """创建新会话"""
    # 验证模板存在
    result = await db.execute(select(Template).where(Template.id == body.template_id))
    template = result.scalar_one_or_none()
    if not template:
        raise HTTPException(status_code=404, detail="Template not found")

    session = Session(template_id=body.template_id, status="selecting")
    db.add(session)
    await db.commit()
    await db.refresh(session)

    return SessionResponse(
        id=session.id,
        template_id=session.template_id,
        status=session.status,
        created_at=session.created_at,
        updated_at=session.updated_at,
        iteration_count=0,
    )


@router.get("/sessions/{session_id}", response_model=SessionResponse)
async def get_session(session_id: str, db: AsyncSession = Depends(get_db)):
    """获取会话详情"""
    result = await db.execute(
        select(Session).where(Session.id == session_id).options(selectinload(Session.iterations))
    )
    session = result.scalar_one_or_none()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    return SessionResponse(
        id=session.id,
        template_id=session.template_id,
        status=session.status,
        created_at=session.created_at,
        updated_at=session.updated_at,
        iteration_count=len(session.iterations) if session.iterations else 0,
    )


@router.get("/sessions/{session_id}/iterations", response_model=IterationListResponse)
async def list_iterations(session_id: str, db: AsyncSession = Depends(get_db)):
    """获取会话的所有迭代记录"""
    # 验证会话存在
    result = await db.execute(select(Session).where(Session.id == session_id))
    if not result.scalar_one_or_none():
        raise HTTPException(status_code=404, detail="Session not found")

    result = await db.execute(
        select(Iteration)
        .where(Iteration.session_id == session_id)
        .order_by(Iteration.iteration_number)
    )
    iterations = result.scalars().all()

    return IterationListResponse(
        iterations=[IterationResponse.model_validate(it) for it in iterations],
        total=len(iterations),
    )


@router.get("/sessions/{session_id}/iterations/{iteration_number}", response_model=IterationResponse)
async def get_iteration(session_id: str, iteration_number: int, db: AsyncSession = Depends(get_db)):
    """获取单次迭代详情"""
    result = await db.execute(
        select(Iteration).where(
            Iteration.session_id == session_id,
            Iteration.iteration_number == iteration_number,
        )
    )
    iteration = result.scalar_one_or_none()
    if not iteration:
        raise HTTPException(status_code=404, detail="Iteration not found")
    return IterationResponse.model_validate(iteration)
