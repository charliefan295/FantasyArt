/** 创作主容器 - 根据阶段渲染不同组件 */
"use client";

import { useCreationStore } from "@/store/creation";
import type { TemplateDetail } from "@/lib/api";
import { TemplateInfoBar } from "./TemplateInfoBar";
import { PromptEditor } from "./PromptEditor";
import { PolishReview } from "./PolishReview";
import { GenerationWaiting } from "./GenerationWaiting";
import { ImageResult } from "./ImageResult";
import { SaveComplete } from "./SaveComplete";
import { useEffect } from "react";
import { useCreationFlow } from "@/hooks/useCreationFlow";

interface Props {
  template: TemplateDetail;
}

export function CreationWorkspace({ template }: Props) {
  const stage = useCreationStore((s) => s.stage);
  const flow = useCreationFlow();

  // 页面加载时连接 WebSocket
  useEffect(() => {
    flow.connect();
    return () => {};
  }, []);

  return (
    <div className="space-y-6">
      <TemplateInfoBar template={template} />

      {stage === "drafting" && <PromptEditor template={template} />}
      {stage === "polishing" && <GenerationWaiting message="正在分析您的提示词，补充缺失维度..." />}
      {(stage === "reviewing") && <PolishReview template={template} />}
      {stage === "generating" && <GenerationWaiting message="正在生成图片..." />}
      {(stage === "result" || stage === "iterating") && <ImageResult template={template} />}
      {stage === "completed" && <SaveComplete />}
    </div>
  );
}
