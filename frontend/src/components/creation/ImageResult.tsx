/** 结果展示 & 迭代修改组件 */
"use client";

import { useState } from "react";
import type { TemplateDetail } from "@/lib/api";
import { useCreationStore } from "@/store/creation";
import { useCreationFlow } from "@/hooks/useCreationFlow";
import { ModificationInput } from "./ModificationInput";
import { IterationHistory } from "./IterationHistory";
import { IntegrationInsight } from "./IntegrationInsight";
import { ZoomIn, Download, RefreshCw, Check, ChevronDown, ChevronUp } from "lucide-react";

interface Props {
  template: TemplateDetail;
}

export function ImageResult({ template }: Props) {
  const store = useCreationStore();
  const flow = useCreationFlow();
  const [showPrompt, setShowPrompt] = useState(false);
  const [isFullscreen, setIsFullscreen] = useState(false);

  const handleAccept = () => {
    flow.acceptResult();
  };

  const handleRegenerate = () => {
    flow.generateImage();
  };

  return (
    <div className="space-y-6 animate-fade-in">
      {/* 图片展示区 */}
      <div className="grid grid-cols-1 lg:grid-cols-[1fr_280px] gap-6">
        {/* 主图区域 */}
        <div className="card overflow-hidden">
          {/* 图片 */}
          <div
            className={`relative bg-surface-900 flex items-center justify-center ${
              isFullscreen ? "fixed inset-0 z-50" : "aspect-square"
            }`}
            onClick={() => isFullscreen && setIsFullscreen(false)}
          >
            {store.currentImageUrl ? (
              <>
                <img
                  src={store.currentImageUrl}
                  alt={`生成结果 - 迭代 ${store.iterationNumber}`}
                  className={`${isFullscreen ? "max-w-full max-h-full object-contain" : "w-full h-full object-cover"}`}
                />
                {!isFullscreen && (
                  <div className="absolute bottom-3 right-3 flex gap-2">
                    <button
                      onClick={() => setIsFullscreen(true)}
                      className="p-2 rounded-lg bg-black/50 text-white hover:bg-black/70 transition-colors"
                      title="全屏查看"
                    >
                      <ZoomIn className="w-4 h-4" />
                    </button>
                  </div>
                )}
              </>
            ) : (
              <div className="text-surface-500 flex flex-col items-center gap-3">
                <RefreshCw className="w-12 h-12 animate-spin opacity-50" />
                <span className="text-sm">等待图片生成...</span>
              </div>
            )}
          </div>

          {/* 操作栏 */}
          {store.currentImageUrl && (
            <div className="p-4 border-t border-surface-200 flex items-center gap-3 flex-wrap">
              <button
                onClick={handleRegenerate}
                className="btn-secondary text-sm"
              >
                <RefreshCw className="w-4 h-4" />
                重新生成
              </button>

              <button
                onClick={handleAccept}
                className="btn-primary text-sm"
              >
                <Check className="w-4 h-4" />
                接受保存
              </button>

              <a
                href={store.currentImageUrl}
                target="_blank"
                rel="noopener noreferrer"
                download
                className="btn-ghost text-sm"
              >
                <Download className="w-4 h-4" />
                下载
              </a>

              <button
                onClick={() => setShowPrompt(!showPrompt)}
                className="btn-ghost text-sm ml-auto"
              >
                {showPrompt ? <ChevronUp className="w-4 h-4" /> : <ChevronDown className="w-4 h-4" />}
                查看提示词
              </button>
            </div>
          )}

          {/* 当前使用的提示词（折叠） */}
          {showPrompt && (
            <div className="px-4 pb-4 animate-fade-in">
              <div className="p-4 rounded-xl bg-surface-50 border border-surface-200">
                <p className="text-sm text-surface-600 whitespace-pre-wrap">
                  {store.currentPrompt || "无提示词"}
                </p>
              </div>
            </div>
          )}
        </div>

        {/* 侧栏 */}
        <div className="space-y-4">
          {/* 迭代历史 */}
          <IterationHistory />

          {/* 修改分类洞察 */}
          {store.classifiedChanges.length > 0 && (
            <IntegrationInsight changes={store.classifiedChanges} />
          )}
        </div>
      </div>

      {/* 修改输入区 */}
      <ModificationInput onSubmit={flow.submitModification} isLoading={flow.isLoading} />

      {/* 错误提示 */}
      {flow.error && (
        <div className="p-3 rounded-xl bg-red-50 border border-red-200 text-sm text-red-700 text-center">
          {flow.error}
        </div>
      )}
    </div>
  );
}
