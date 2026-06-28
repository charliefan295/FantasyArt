/** 修改分类结果展示组件 */
"use client";

import { Brain, Pencil, Plus, Trash2, Zap, Minus, Palette, Layout } from "lucide-react";

interface ClassifiedChange {
  type: string;
  target_element: string;
  new_value: string;
  confidence: number;
}

interface Props {
  changes: ClassifiedChange[];
}

const TYPE_CONFIG: Record<string, { icon: typeof Pencil; label: string; color: string }> = {
  correction: { icon: Pencil, label: "修正", color: "text-blue-600 bg-blue-50 border-blue-200" },
  addition: { icon: Plus, label: "新增", color: "text-green-600 bg-green-50 border-green-200" },
  removal: { icon: Trash2, label: "删除", color: "text-red-600 bg-red-50 border-red-200" },
  intensify: { icon: Zap, label: "加强", color: "text-orange-600 bg-orange-50 border-orange-200" },
  diminish: { icon: Minus, label: "减弱", color: "text-purple-600 bg-purple-50 border-purple-200" },
  style_shift: { icon: Palette, label: "风格", color: "text-pink-600 bg-pink-50 border-pink-200" },
  composition: { icon: Layout, label: "构图", color: "text-teal-600 bg-teal-50 border-teal-200" },
};

function ConfidenceBar({ confidence }: { confidence: number }) {
  const pct = Math.round(confidence * 100);
  const color =
    pct >= 90 ? "bg-green-500" : pct >= 70 ? "bg-yellow-500" : "bg-red-500";

  return (
    <div className="flex items-center gap-1.5">
      <div className="w-12 h-1.5 rounded-full bg-surface-200 overflow-hidden">
        <div
          className={`h-full rounded-full ${color} transition-all`}
          style={{ width: `${pct}%` }}
        />
      </div>
      <span className="text-[10px] text-surface-500">{pct}%</span>
    </div>
  );
}

export function IntegrationInsight({ changes }: Props) {
  return (
    <div className="card p-4 animate-slide-up">
      <div className="flex items-center gap-2 mb-3">
        <Brain className="w-4 h-4 text-primary-500" />
        <h4 className="text-sm font-semibold text-surface-700">系统识别</h4>
      </div>

      <div className="space-y-2">
        {changes.map((change, i) => {
          const config = TYPE_CONFIG[change.type] || TYPE_CONFIG.addition;
          const Icon = config.icon;
          return (
            <div
              key={i}
              className={`p-3 rounded-lg border ${config.color.split(" ").slice(1).join(" ")}`}
            >
              <div className="flex items-center gap-2 mb-1">
                <Icon className={`w-3.5 h-3.5 ${config.color.split(" ")[0]}`} />
                <span className={`text-xs font-semibold ${config.color.split(" ")[0]}`}>
                  {config.label}
                </span>
              </div>
              <p className="text-xs text-surface-600 mb-1.5">
                {change.target_element} → {change.new_value}
              </p>
              <ConfidenceBar confidence={change.confidence} />
            </div>
          );
        })}
      </div>
    </div>
  );
}
