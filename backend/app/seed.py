"""种子数据 - 预置模板"""
import asyncio
from app.db import async_session, init_db
from app.models.template import Template

SEED_TEMPLATES = [
    {
        "slug": "fantasy-art",
        "name": "幻想艺术",
        "description": "史诗级奇幻插画风格，适合龙、魔法、中世纪奇幻场景",
        "category": "illustration",
        "system_prompt": "Create a masterpiece fantasy illustration with epic scale, dramatic lighting, and intricate details. Style: high fantasy digital painting, trending on ArtStation, professional concept art.",
        "negative_prompt": "blurry, low quality, distorted, ugly, watermark, text, signature, deformed",
        "prompt_style_guide": "幻想艺术风格：史诗感、戏剧性光影、丰富细节。使用暖色调（金色、琥珀色）和冷色调（深蓝、紫色）的对比。构图要有纵深感和宏伟感。",
        "model_provider": "dalle",
        "model_name": "dall-e-3",
        "default_params": {"quality": "hd", "size": "1024x1024"},
        "aspect_ratio": "1:1",
        "locked_params": ["size"],
        "preview_image_url": "/templates/fantasy-art.jpg",
        "is_active": True,
    },
    {
        "slug": "anime-scene",
        "name": "动漫场景",
        "description": "日式动画风格，适合二次元角色、动漫场景和轻小说插画",
        "category": "anime",
        "system_prompt": "Create a beautiful anime-style illustration with clean linework, vibrant colors, and soft lighting. Style: Studio Ghibli inspired, Makoto Shinkai aesthetics, detailed background art.",
        "negative_prompt": "realistic, photorealistic, 3d, blurry, low quality, deformed face, bad anatomy",
        "prompt_style_guide": "日式动漫风格：清新色彩、柔和光影、干净线条。参考新海诚/吉卜力美学，注重氛围营造和细节刻画。人物要有生动表情，背景要有层次感。",
        "model_provider": "dalle",
        "model_name": "dall-e-3",
        "default_params": {"quality": "hd", "size": "1024x1024"},
        "aspect_ratio": "16:9",
        "locked_params": ["size"],
        "preview_image_url": "/templates/anime-scene.jpg",
        "is_active": True,
    },
    {
        "slug": "cinematic-photo",
        "name": "电影摄影",
        "description": "电影级写实摄影风格，适合人像、街拍和电影感场景",
        "category": "photography",
        "system_prompt": "Create a cinematic photograph with professional lighting, shallow depth of field, and rich color grading. Style: shot on ARRI Alexa, cinematic color grading, golden hour lighting, 35mm film aesthetic.",
        "negative_prompt": "cartoon, illustration, painting, 3d render, low quality, overexposed, blurry",
        "prompt_style_guide": "电影摄影风格：专业布光、浅景深、电影调色。使用黄金时刻自然光或精心布置的人造光。构图遵循电影构图法则（三分法、引导线）。",
        "model_provider": "dalle",
        "model_name": "dall-e-3",
        "default_params": {"quality": "hd", "size": "1024x1024"},
        "aspect_ratio": "3:4",
        "locked_params": ["size"],
        "preview_image_url": "/templates/cinematic-photo.jpg",
        "is_active": True,
    },
    {
        "slug": "3d-render",
        "name": "3D 渲染",
        "description": "高质量 3D 渲染风格，适合产品展示、建筑可视化和角色设计",
        "category": "3d",
        "system_prompt": "Create a stunning 3D render with photorealistic materials, global illumination, and subsurface scattering. Style: Octane Render, Blender Cycles, hyper-detailed, 8K resolution.",
        "negative_prompt": "2d, flat, cartoon, sketch, low poly, jagged edges, texture artifacts",
        "prompt_style_guide": "3D 渲染风格：照片级材质、全局光照、次表面散射。使用 PBR 材质系统，注重反射、折射和纹理细节。构图突出产品/角色的质感和体积感。",
        "model_provider": "dalle",
        "model_name": "dall-e-3",
        "default_params": {"quality": "hd", "size": "1024x1024"},
        "aspect_ratio": "1:1",
        "locked_params": ["size"],
        "preview_image_url": "/templates/3d-render.jpg",
        "is_active": True,
    },
    {
        "slug": "pixel-art",
        "name": "像素艺术",
        "description": "复古像素风格，适合游戏资产、像素场景和独立游戏美术",
        "category": "illustration",
        "system_prompt": "Create a beautiful pixel art image with clean pixels, limited color palette, and retro game aesthetic. Style: 16-bit RPG game art, vibrant colors, crisp pixel edges, SNES-era inspired.",
        "negative_prompt": "smooth, blurry, realistic, 3d, anti-aliased, gradient, high resolution texture",
        "prompt_style_guide": "像素艺术风格：清晰像素边缘、限定色板、复古游戏美学。参考 16-bit RPG 游戏美术，注重色彩对比和像素级细节。使用抖动和色块来表现光影。",
        "model_provider": "dalle",
        "model_name": "dall-e-3",
        "default_params": {"quality": "standard", "size": "1024x1024"},
        "aspect_ratio": "1:1",
        "locked_params": ["size"],
        "preview_image_url": "/templates/pixel-art.jpg",
        "is_active": True,
    },
]


async def seed_templates():
    """插入种子模板数据"""
    await init_db()

    async with async_session() as session:
        from sqlalchemy import select

        for data in SEED_TEMPLATES:
            # 检查是否已存在
            result = await session.execute(
                select(Template).where(Template.slug == data["slug"])
            )
            existing = result.scalar_one_or_none()

            if existing:
                print(f"模板已存在，跳过: {data['slug']}")
                continue

            template = Template(**data)
            session.add(template)
            print(f"创建模板: {data['name']} ({data['slug']})")

        await session.commit()
        print("种子数据导入完成！")


if __name__ == "__main__":
    asyncio.run(seed_templates())
