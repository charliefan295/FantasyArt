/** 生成等待动画组件 */
"use client";

import { Loader2, Sparkles } from "lucide-react";

interface Props {
  message?: string;
}

export function GenerationWaiting({ message = "正在处理..." }: Props) {
  return (
    <div className="card p-12 text-center animate-fade-in">
      {/* 动画 */}
      <div className="relative w-24 h-24 mx-auto mb-6">
        <div className="absolute inset-0 rounded-full bg-gradient-to-br from-primary-400 to-primary-600 animate-pulse-slow opacity-20" />
        <div className="absolute inset-2 rounded-full bg-gradient-to-br from-primary-300 to-primary-500 animate-pulse-slow opacity-30" style={{ animationDelay: "0.5s" }} />
        <div className="absolute inset-0 flex items-center justify-center">
          <Sparkles className="w-10 h-10 text-primary-500 animate-pulse" />
        </div>
      </div>

      {/* 状态 */}
      <div className="flex items-center justify-center gap-2 mb-3">
        <Loader2 className="w-5 h-5 text-primary-500 animate-spin" />
        <span className="text-lg font-semibold text-surface-700">{message}</span>
      </div>

      <p className="text-sm text-surface-400">
        这可能需要 10-30 秒，请耐心等待
      </p>

      {/* 骨架提示词 */}
      <div className="mt-8 max-w-md mx-auto">
        <div className="h-3 skeleton rounded-lg mb-2" />
        <div className="h-3 skeleton rounded-lg mb-2 w-5/6" />
        <div className="h-3 skeleton rounded-lg w-4/6" />
      </div>
    </div>
  );
}
