/** 迭代历史侧栏 */
"use client";

import { useCreationStore } from "@/store/creation";
import { History, ChevronLeft } from "lucide-react";

export function IterationHistory() {
  const history = useCreationStore((s) => s.iterationHistory);
  const iterationNumber = useCreationStore((s) => s.iterationNumber);

  if (history.length === 0) return null;

  return (
    <div className="card p-4">
      <div className="flex items-center gap-2 mb-3">
        <History className="w-4 h-4 text-surface-500" />
        <h4 className="text-sm font-semibold text-surface-700">
          迭代历史
        </h4>
        <span className="text-xs text-surface-400 ml-auto">
          {iterationNumber} / {history.length}
        </span>
      </div>

      <div className="space-y-2 max-h-[400px] overflow-y-auto">
        {history.map((record) => (
          <div
            key={record.iterationNumber}
            className={`flex items-center gap-3 p-2 rounded-lg transition-colors cursor-pointer ${
              record.iterationNumber === iterationNumber
                ? "bg-primary-50 border border-primary-200"
                : "hover:bg-surface-50 border border-transparent"
            }`}
          >
            {/* 缩略图 */}
            <div className="w-14 h-14 rounded-lg overflow-hidden bg-surface-200 flex-shrink-0">
              {record.imageUrl ? (
                <img
                  src={record.imageUrl}
                  alt={`迭代 ${record.iterationNumber}`}
                  className="w-full h-full object-cover"
                />
              ) : (
                <div className="w-full h-full skeleton" />
              )}
            </div>

            {/* 信息 */}
            <div className="flex-1 min-w-0">
              <div className="flex items-center gap-2">
                <span className="text-xs font-semibold text-surface-700">
                  #{record.iterationNumber}
                </span>
                {record.iterationNumber === 1 && (
                  <span className="text-[10px] px-1.5 py-0.5 rounded bg-primary-100 text-primary-600">
                    初版
                  </span>
                )}
              </div>
              <p className="text-xs text-surface-500 truncate mt-0.5">
                {record.prompt.slice(0, 40)}...
              </p>
            </div>
          </div>
        ))}
      </div>

      {/* 回退提示 */}
      <p className="text-xs text-surface-400 mt-3 text-center">
        点击历史版本可回退并分支生成
      </p>
    </div>
  );
}
