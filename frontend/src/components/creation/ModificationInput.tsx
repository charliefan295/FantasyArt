/** 修改建议输入组件 */
"use client";

import { useState } from "react";
import { Send, Lightbulb } from "lucide-react";

interface Props {
  onSubmit: (modification: string) => void;
  isLoading: boolean;
}

const SUGGESTIONS = [
  "把背景换成星空",
  "增加暖色调光照",
  "把主体移到画面左侧",
  "添加飘落的花瓣",
  "改为水彩画风格",
];

export function ModificationInput({ onSubmit, isLoading }: Props) {
  const [value, setValue] = useState("");

  const handleSubmit = () => {
    if (!value.trim() || isLoading) return;
    onSubmit(value.trim());
    setValue("");
  };

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSubmit();
    }
  };

  return (
    <div className="card p-5">
      <div className="flex items-center gap-2 mb-3">
        <Lightbulb className="w-4 h-4 text-amber-500" />
        <h4 className="font-semibold text-surface-800">需要修改什么？</h4>
        <span className="text-xs text-surface-400 ml-auto">
          Enter 发送 · Shift+Enter 换行
        </span>
      </div>

      {/* 建议标签 */}
      <div className="flex gap-2 mb-3 flex-wrap">
        {SUGGESTIONS.map((suggestion) => (
          <button
            key={suggestion}
            onClick={() => {
              setValue((prev) => (prev ? `${prev}，${suggestion}` : suggestion));
            }}
            className="px-3 py-1.5 rounded-lg bg-surface-100 text-surface-600 text-xs hover:bg-surface-200 hover:text-surface-800 transition-colors"
          >
            {suggestion}
          </button>
        ))}
      </div>

      {/* 输入区 */}
      <div className="flex gap-3">
        <textarea
          value={value}
          onChange={(e) => setValue(e.target.value)}
          onKeyDown={handleKeyDown}
          placeholder="例如：把龙改成蓝色，加一个骑士..."
          rows={2}
          className="input-field resize-none flex-1"
        />
        <button
          onClick={handleSubmit}
          disabled={!value.trim() || isLoading}
          className="btn-primary self-end"
        >
          <Send className="w-4 h-4" />
          {isLoading ? "处理中..." : "修改生成"}
        </button>
      </div>
    </div>
  );
}
