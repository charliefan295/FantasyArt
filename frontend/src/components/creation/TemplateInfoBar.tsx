/** 模板信息栏 */
"use client";

import type { TemplateDetail } from "@/lib/api";
import { useCreationStore } from "@/store/creation";
import { Palette, Maximize, Cpu } from "lucide-react";

interface Props {
  template: TemplateDetail;
}

export function TemplateInfoBar({ template }: Props) {
  const iterationNumber = useCreationStore((s) => s.iterationNumber);

  return (
    <div className="card p-4">
      <div className="flex items-center gap-4 flex-wrap">
        <div className="flex items-center gap-2">
          <Palette className="w-4 h-4 text-primary-500" />
          <span className="font-semibold text-surface-900">{template.name}</span>
        </div>

        <div className="flex items-center gap-1 text-sm text-surface-500">
          <Maximize className="w-3.5 h-3.5" />
          <span>{template.aspect_ratio}</span>
        </div>

        <div className="flex items-center gap-1 text-sm text-surface-500">
          <Cpu className="w-3.5 h-3.5" />
          <span>{template.model_name}</span>
        </div>

        {iterationNumber > 0 && (
          <div className="ml-auto">
            <span className="inline-flex items-center gap-1 px-3 py-1 rounded-lg bg-primary-50 text-primary-700 text-sm font-medium">
              迭代 {iterationNumber}
            </span>
          </div>
        )}
      </div>

      <p className="mt-2 text-sm text-surface-500">{template.description}</p>
    </div>
  );
}
