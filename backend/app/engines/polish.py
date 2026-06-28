"""提示词润色引擎 (PromptPolishEngine)

本地 Demo 模式：基于规则的智能润色。
如果配置了 LLM API Key，则使用 LLM 进行更强大的润色。
"""
import re
import logging
import json
from dataclasses import dataclass, field
from app.config import settings

logger = logging.getLogger(__name__)

ALL_DIMENSIONS = ["主体", "风格", "构图", "光影", "色彩", "氛围", "细节"]

# 各维度的润色模板
DIMENSION_TEMPLATES = {
    "主体": ["the main subject is clearly visible", "detailed character/subject design"],
    "风格": ["digital art style", "high quality illustration"],
    "构图": ["well-composed shot", "balanced composition", "rule of thirds"],
    "光影": ["dramatic lighting", "soft natural light", "cinematic lighting", "volumetric lighting"],
    "色彩": ["vibrant colors", "rich color palette", "harmonious color scheme"],
    "氛围": ["atmospheric", "immersive atmosphere", "moody ambiance"],
    "细节": ["intricate details", "fine textures", "sharp focus on details"],
}

STYLE_KEYWORDS = {
    "fantasy": ["epic fantasy", "magical", "mythical atmosphere", "fantasy art", "trending on ArtStation"],
    "anime": ["anime style", "clean linework", "vibrant cel shading", "Studio Ghibli inspired"],
    "photography": ["photorealistic", "shot on professional camera", "cinematic color grading", "shallow depth of field"],
    "3d": ["3D render", "photorealistic materials", "global illumination", "Octane Render quality"],
    "pixel": ["pixel art", "retro game aesthetic", "16-bit style", "crisp pixel edges"],
    "illustration": ["digital painting", "concept art", "illustration", "detailed artwork"],
}


@dataclass
class PolishResult:
    polished_prompt: str
    original_prompt: str
    changes_summary: list[str] = field(default_factory=list)
    missing_dimensions: list[str] = field(default_factory=list)


class PromptPolishEngine:
    """提示词润色引擎 - 本地规则版本"""

    def _check_dimensions(self, raw_prompt: str) -> list[str]:
        """基于关键词检查缺失维度"""
        dimension_keywords = {
            "主体": ["主体", "角色", "人物", "动物", "建筑", "龙", "骑士", "character", "subject", "dragon", "knight", "person"],
            "风格": ["风格", "画风", "style", "fantasy", "anime", "realistic", "oil painting", "水彩"],
            "构图": ["构图", "视角", "composition", "perspective", "wide shot", "close-up", "俯视", "仰视"],
            "光影": ["光影", "光照", "光线", "lighting", "shadow", "sunlight", "golden hour", "volumetric"],
            "色彩": ["色彩", "颜色", "色调", "color", "palette", "warm", "cool", "vibrant", "蓝色", "红色", "金色"],
            "氛围": ["氛围", "气氛", "atmosphere", "mood", "ambiance", "mysterious", "peaceful", "epic"],
            "细节": ["细节", "纹理", "detail", "texture", "intricate", "精细", "复杂"],
        }
        missing = []
        for dim, keywords in dimension_keywords.items():
            if not any(kw.lower() in raw_prompt.lower() for kw in keywords):
                missing.append(dim)
        return missing

    def _detect_style(self, raw_prompt: str, style_guide: str) -> list[str]:
        """检测风格关键词"""
        style_phrases = []
        for style, phrases in STYLE_KEYWORDS.items():
            if style in raw_prompt.lower() or style in style_guide.lower():
                style_phrases.extend(phrases[:2])
        if not style_phrases:
            style_phrases = ["digital art", "high quality", "detailed"]
        return style_phrases

    def _expand_prompt(self, raw_prompt: str, missing_dims: list[str],
                        style_guide: str) -> str:
        """基于规则扩展提示词"""
        parts = [raw_prompt.strip()]

        # 补充风格
        style_phrases = self._detect_style(raw_prompt, style_guide)
        parts.append(", ".join(style_phrases))

        # 补充缺失维度
        for dim in missing_dims:
            templates = DIMENSION_TEMPLATES.get(dim, [])
            if templates:
                import random
                parts.append(random.choice(templates))

        # 补充通用质量词
        parts.append("masterpiece")
        parts.append("best quality")

        # 限制长度在 200 字左右
        result = ", ".join(parts)
        if len(result) > 600:
            result = result[:600].rsplit(",", 1)[0]

        return result

    async def polish(self, raw_prompt: str, style_guide: str = "",
                      max_retries: int = 2) -> PolishResult:
        """执行润色管道

        Args:
            raw_prompt: 用户原始提示词
            style_guide: 模板风格指南
            max_retries: 忽略（本地模式）

        Returns:
            PolishResult: 润色结果
        """
        logger.info(f"开始润色提示词 (本地模式): {raw_prompt[:50]}...")

        # 第1步：维度检查
        missing_dims = self._check_dimensions(raw_prompt)
        logger.info(f"缺失维度: {missing_dims}")

        # 第2步：扩展
        polished = self._expand_prompt(raw_prompt, missing_dims, style_guide)

        # 生成变更摘要
        changes_summary = []
        if missing_dims:
            changes_summary.append(f"✓ 已补充 {', '.join(missing_dims)} 等维度的描述")

        return PolishResult(
            polished_prompt=polished,
            original_prompt=raw_prompt,
            changes_summary=changes_summary,
            missing_dimensions=missing_dims,
        )


# 全局单例
polish_engine = PromptPolishEngine()
