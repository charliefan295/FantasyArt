"""提示词整合引擎 (PromptIntegrationEngine) - 本地规则版本

1. 意图分类 - 基于关键词分类修改意图
2. 冲突解决 - 规则引擎应用修改
3. 连贯性合并 - 重写保证流畅
"""
import re
import logging
from dataclasses import dataclass, field
from app.schemas.iteration import ClassifiedChange, ChangeType

logger = logging.getLogger(__name__)


@dataclass
class IntegrationResult:
    integrated_prompt: str
    changes: list[ClassifiedChange] = field(default_factory=list)


class PromptIntegrationEngine:
    """提示词整合引擎 - 本地规则版本"""

    # 修改类型关键词
    TYPE_KEYWORDS = {
        ChangeType.CORRECTION: ["改", "换成", "变为", "改成", "改为", "变成", "替换", "修改", "change", "replace"],
        ChangeType.ADDITION: ["加", "添加", "增加", "加上", "加入", "新增", "再", "也", "还有", "add", "also", "include"],
        ChangeType.REMOVAL: ["去掉", "删除", "移除", "不要", "去除", "取消", "remove", "delete", "without"],
        ChangeType.INTENSIFY: ["更", "更加", "更强", "更亮", "加强", "增强", "加大", "more", "stronger", "brighter", "enhance"],
        ChangeType.DIMINISH: ["少一点", "简单", "弱", "淡", "轻", "降低", "减少", "less", "simpler", "lighter", "reduce"],
        ChangeType.STYLE_SHIFT: ["风格", "画风", "style", "改成.*风格", "换成.*画风"],
        ChangeType.COMPOSITION: ["构图", "位置", "放到", "移到", "左侧", "右侧", "上方", "下方", "中间", "composition", "left", "right", "top", "bottom"],
    }

    def _classify_changes(self, modification: str, current_prompt: str) -> list[ClassifiedChange]:
        """基于关键词分类修改意图"""
        changes = []

        # 按逗号、分号、句号拆分子句
        clauses = re.split(r'[，,;；。\.]', modification)
        clauses = [c.strip() for c in clauses if c.strip()]

        if not clauses:
            clauses = [modification.strip()]

        for clause in clauses:
            best_type = ChangeType.ADDITION
            best_confidence = 0.3

            for change_type, keywords in self.TYPE_KEYWORDS.items():
                for kw in keywords:
                    if re.search(kw, clause.lower()):
                        confidence = 0.85 if len(kw) > 2 else 0.7
                        if confidence > best_confidence:
                            best_type = change_type
                            best_confidence = confidence

            # 提取目标元素和新值
            target = clause[:30]
            new_value = clause

            changes.append(ClassifiedChange(
                type=best_type,
                target_element=target,
                new_value=new_value,
                confidence=best_confidence,
            ))

        return changes

    def _merge_prompt(self, current_prompt: str, changes: list[ClassifiedChange],
                       system_prompt: str = "", style_guide: str = "") -> str:
        """基于规则合并提示词"""
        parts = [current_prompt.strip()]

        for change in changes:
            if change.type == ChangeType.ADDITION:
                parts.append(f"with {change.new_value}")
            elif change.type == ChangeType.CORRECTION:
                # 简单替换
                parts.append(f"changed to include {change.new_value}")
            elif change.type == ChangeType.REMOVAL:
                parts.append(f"without {change.new_value}")
            elif change.type == ChangeType.INTENSIFY:
                parts.append(f"with more intense {change.new_value}")
            elif change.type == ChangeType.DIMINISH:
                parts.append(f"with subtler {change.new_value}")
            elif change.type == ChangeType.STYLE_SHIFT:
                parts.append(f"in {change.new_value} style")
            elif change.type == ChangeType.COMPOSITION:
                parts.append(f"with composition adjusted: {change.new_value}")
            else:
                parts.append(f"additionally: {change.new_value}")

        result = ". ".join(parts)
        # 限制长度
        if len(result) > 800:
            result = result[:800].rsplit(".", 1)[0] + "."
        return result

    async def integrate(self, modification: str, current_prompt: str,
                         system_prompt: str = "", style_guide: str = "") -> IntegrationResult:
        """执行完整的提示词整合流程"""
        logger.info(f"开始整合修改意见 (本地模式): {modification[:50]}...")

        # 第1步：分类
        changes = self._classify_changes(modification, current_prompt)
        logger.info(f"分类结果: {[(c.type.value, c.target_element[:20]) for c in changes]}")

        # 第2+3步：合并
        integrated = self._merge_prompt(current_prompt, changes, system_prompt, style_guide)

        return IntegrationResult(
            integrated_prompt=integrated,
            changes=changes,
        )


# 全局单例
integration_engine = PromptIntegrationEngine()
