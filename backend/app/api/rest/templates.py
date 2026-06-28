"""模板 REST API"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import get_db
from app.models.template import Template
from app.schemas.template import TemplateSummary, TemplateDetail, TemplateListResponse

router = APIRouter(tags=["templates"])


@router.get("/templates", response_model=TemplateListResponse)
async def list_templates(
    category: str = Query(default="all", description="分类筛选"),
    sort: str = Query(default="name", description="排序字段"),
    db: AsyncSession = Depends(get_db),
):
    """获取模板列表"""
    query = select(Template).where(Template.is_active == True)

    if category and category != "all":
        query = query.where(Template.category == category)

    if sort == "name":
        query = query.order_by(Template.name)
    elif sort == "created":
        query = query.order_by(Template.created_at.desc())

    # 计数
    count_query = select(func.count()).select_from(query.subquery())
    total = (await db.execute(count_query)).scalar() or 0

    # 查询
    result = await db.execute(query)
    templates = result.scalars().all()

    return TemplateListResponse(
        templates=[TemplateSummary.model_validate(t) for t in templates],
        total=total,
    )


@router.get("/templates/{slug}", response_model=TemplateDetail)
async def get_template(slug: str, db: AsyncSession = Depends(get_db)):
    """获取模板详情"""
    result = await db.execute(select(Template).where(Template.slug == slug, Template.is_active == True))
    template = result.scalar_one_or_none()
    if not template:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Template not found")
    return TemplateDetail.model_validate(template)
