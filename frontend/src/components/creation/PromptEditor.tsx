/** 提示词输入组件 */
"use client";

import { useState } from "react";
import type { TemplateDetail } from "@/lib/api";
import { useCreationFlow } from "@/hooks/useCreationFlow";
import { Wand2, ChevronDown, ChevronUp } from "lucide-react";

interface Props {
  template: TemplateDetail;
}

export function PromptEditor({ template }: Props) {
  const [prompt, setPrompt] = useState("");
  const [showAdvanced, setShowAdvanced] = useState(false);
  const flow = useCreationFlow();

  const handleSubmit = () => {
    if (!prompt.trim()) return;
    flow.submitForPolish(prompt);
  };

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === "Enter" && e.ctrlKey) {
      handleSubmit();
    }
  };

  return (
    <div className="card p-6 animate-slide-up">
      <h3 className="text-lg font-semibold text-surface-900 mb-2">
        描述你想要生成的图片
      </h3>
      <p className="text-sm text-surface-500 mb-4">
        输入简单的描述即可，AI 会自动帮你润色补充细节。
        当前模板：<span className="text-primary-600 font-medium">{template.name}</span>
        ，风格为 {template.prompt_style_guide.slice(0, 50)}...
      </p>

      {/* 输入区 */}
      <div className="space-y-4">
        <textarea
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
          onKeyDown={handleKeyDown}
          placeholder="例如：一个魔法森林中的瀑布，阳光透过树叶洒在水面上..."
          rows={6}
          className="input-field resize-none"
          autoFocus
        />

        {/* 高级设置 */}
        <div>
          <button
            onClick={() => setShowAdvanced(!showAdvanced)}
            className="btn-ghost text-sm"
          >
            {showAdvanced ? <ChevronUp className="w-4 h-4" /> : <ChevronDown className="w-4 h-4" />}
            高级设置
          </button>

          {showAdvanced && (
            <div className="mt-3 p-4 rounded-xl bg-surface-50 border border-surface-200 space-y-3">
              <div>
                <label className="block text-sm font-medium text-surface-700 mb-1">Seed (随机种子)</label>
                <input
                  type="number"
                  placeholder="留空使用随机种子"
                  className="input-field"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-surface-700 mb-1">锁定参数</label>
                <div className="flex gap-2 flex-wrap">
                  {template.locked_params?.map((param) => (
                    <span key={param} className="px-2 py-1 rounded-md bg-surface-200 text-surface-600 text-xs">
                      🔒 {param}
                    </span>
                  ))}
                  {(!template.locked_params || template.locked_params.length === 0) && (
                    <span className="text-xs text-surface-400">无锁定参数</span>
                  )}
                </div>
              </div>
            </div>
          )}
        </div>
      </div>

      {/* 操作按钮 */}
      <div className="mt-6 flex items-center justify-between">
        <p className="text-xs text-surface-400">
          Ctrl + Enter 快速提交
        </p>
        <button
          onClick={handleSubmit}
          disabled={!prompt.trim() || flow.isLoading}
          className="btn-primary"
        >
          <Wand2 className="w-4 h-4" />
          {flow.isLoading ? "润色中..." : "AI 润色提示词"}
        </button>
      </div>

      {flow.error && (
        <div className="mt-4 p-3 rounded-xl bg-red-50 border border-red-200 text-sm text-red-700">
          {flow.error}
        </div>
      )}
    </div>
  );
}
