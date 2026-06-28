/** 润色确认面板 - 并排对比 */
"use client";

import { useState } from "react";
import type { TemplateDetail } from "@/lib/api";
import { useCreationStore } from "@/store/creation";
import { useCreationFlow } from "@/hooks/useCreationFlow";
import { Check, Edit3, RefreshCw, ArrowRight } from "lucide-react";

interface Props {
  template: TemplateDetail;
}

export function PolishReview({ template }: Props) {
  const store = useCreationStore();
  const flow = useCreationFlow();
  const [isEditing, setIsEditing] = useState(false);
  const [editedPrompt, setEditedPrompt] = useState(store.polishedPrompt);

  const handleConfirm = () => {
    flow.confirmPolish(isEditing ? editedPrompt : store.polishedPrompt);
  };

  const handleRegenerate = () => {
    flow.submitForPolish(store.rawPrompt);
  };

  const handleUseOriginal = () => {
    flow.confirmPolish(store.rawPrompt);
  };

  return (
    <div className="animate-slide-up space-y-6">
      {/* 标题 */}
      <div className="text-center">
        <h3 className="text-xl font-bold text-surface-900">确认润色结果</h3>
        <p className="text-sm text-surface-500 mt-1">
          AI 已为您补充了缺失的细节描述，请确认或编辑后生成
        </p>
      </div>

      {/* 并排对比 */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {/* 原始提示词 */}
        <div className="card p-5">
          <h4 className="text-sm font-semibold text-surface-500 uppercase tracking-wider mb-3">
            您的原始提示词
          </h4>
          <div className="p-4 rounded-xl bg-surface-50 border border-surface-200 min-h-[150px]">
            <p className="text-sm text-surface-700 whitespace-pre-wrap">{store.rawPrompt}</p>
          </div>
        </div>

        {/* 润色后 */}
        <div className="card p-5 border-2 border-primary-200 bg-primary-50/30 relative">
          <div className="absolute -top-3 left-4 px-3 py-1 rounded-full bg-primary-600 text-white text-xs font-semibold">
            AI 润色版本
          </div>
          <h4 className="text-sm font-semibold text-primary-600 uppercase tracking-wider mb-3 mt-1">
            润色后提示词
          </h4>

          {isEditing ? (
            <textarea
              value={editedPrompt}
              onChange={(e) => setEditedPrompt(e.target.value)}
              rows={8}
              className="input-field resize-none min-h-[150px]"
              autoFocus
            />
          ) : (
            <div className="p-4 rounded-xl bg-white border border-primary-200 min-h-[150px]">
              <p className="text-sm text-surface-700 whitespace-pre-wrap">{store.polishedPrompt}</p>
            </div>
          )}
        </div>
      </div>

      {/* 变更摘要 */}
      {store.polishChanges.length > 0 && (
        <div className="card p-4">
          <h4 className="text-sm font-semibold text-surface-700 mb-2">补充的维度</h4>
          <div className="flex gap-2 flex-wrap">
            {store.polishChanges.map((change, i) => (
              <span
                key={i}
                className="inline-flex items-center gap-1 px-3 py-1.5 rounded-lg bg-green-50 text-green-700 text-sm border border-green-200"
              >
                {change}
              </span>
            ))}
          </div>
        </div>
      )}

      {/* 操作按钮 */}
      <div className="flex items-center justify-center gap-3 flex-wrap">
        <button onClick={handleUseOriginal} className="btn-secondary text-sm">
          使用原文
        </button>

        <button onClick={handleRegenerate} className="btn-secondary text-sm">
          <RefreshCw className="w-4 h-4" />
          换种风格重新润色
        </button>

        {isEditing ? (
          <button onClick={() => setIsEditing(false)} className="btn-secondary text-sm">
            取消编辑
          </button>
        ) : (
          <button onClick={() => setIsEditing(true)} className="btn-secondary text-sm">
            <Edit3 className="w-4 h-4" />
            编辑润色结果
          </button>
        )}

        <button onClick={handleConfirm} className="btn-primary">
          <Check className="w-4 h-4" />
          确认并生成图片
          <ArrowRight className="w-4 h-4" />
        </button>
      </div>

      {flow.error && (
        <div className="p-3 rounded-xl bg-red-50 border border-red-200 text-sm text-red-700 text-center">
          {flow.error}
        </div>
      )}
    </div>
  );
}
