/** 完成/保存页面 */
"use client";

import { useRouter } from "next/navigation";
import { useCreationStore } from "@/store/creation";
import { CheckCircle2, Download, Plus, ArrowLeft } from "lucide-react";

export function SaveComplete() {
  const router = useRouter();
  const store = useCreationStore();

  return (
    <div className="card p-12 text-center animate-slide-up max-w-lg mx-auto">
      <CheckCircle2 className="w-16 h-16 text-green-500 mx-auto mb-4" />

      <h3 className="text-2xl font-bold text-surface-900 mb-2">
        创作完成！
      </h3>
      <p className="text-surface-500 mb-6">
        共经过 {store.iterationNumber} 次迭代，图片已生成完毕
      </p>

      {/* 最终图片 */}
      {store.currentImageUrl && (
        <div className="mb-8 rounded-2xl overflow-hidden shadow-lg">
          <img
            src={store.currentImageUrl}
            alt="最终生成结果"
            className="w-full"
          />
        </div>
      )}

      {/* 操作按钮 */}
      <div className="flex items-center justify-center gap-3 flex-wrap">
        {store.currentImageUrl && (
          <a
            href={store.currentImageUrl}
            target="_blank"
            rel="noopener noreferrer"
            download
            className="btn-primary"
          >
            <Download className="w-4 h-4" />
            下载图片
          </a>
        )}

        <button
          onClick={() => {
            store.reset();
            router.push("/");
          }}
          className="btn-secondary"
        >
          <Plus className="w-4 h-4" />
          开始新创作
        </button>
      </div>

      {/* 迭代统计 */}
      <div className="mt-8 p-4 rounded-xl bg-surface-50 border border-surface-200">
        <h4 className="text-sm font-semibold text-surface-700 mb-2">创作统计</h4>
        <div className="grid grid-cols-3 gap-4 text-center">
          <div>
            <div className="text-2xl font-bold text-primary-600">{store.iterationNumber}</div>
            <div className="text-xs text-surface-500">总迭代次数</div>
          </div>
          <div>
            <div className="text-2xl font-bold text-primary-600">
              {store.iterationHistory.length}
            </div>
            <div className="text-xs text-surface-500">生成图片数</div>
          </div>
          <div>
            <div className="text-2xl font-bold text-primary-600">
              {store.selectedTemplate?.name || "-"}
            </div>
            <div className="text-xs text-surface-500">使用模板</div>
          </div>
        </div>
      </div>
    </div>
  );
}
