/** 首页 - 模板画廊 */
"use client";

import { useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { useRouter } from "next/navigation";
import { fetchTemplates, type TemplateSummary } from "@/lib/api";
import { useCreationStore } from "@/store/creation";
import { Sparkles, Palette, Camera, Box, Pen, Grid3X3 } from "lucide-react";

const CATEGORIES = [
  { key: "all", label: "全部", icon: Grid3X3 },
  { key: "illustration", label: "插画", icon: Palette },
  { key: "photography", label: "摄影", icon: Camera },
  { key: "3d", label: "3D", icon: Box },
  { key: "anime", label: "动漫", icon: Sparkles },
  { key: "pixel", label: "像素", icon: Pen },
];

function TemplateCard({ template, onSelect }: { template: TemplateSummary; onSelect: () => void }) {
  return (
    <button
      onClick={onSelect}
      className="group card overflow-hidden text-left transition-all duration-300 hover:shadow-xl hover:-translate-y-1 focus:outline-none focus:ring-2 focus:ring-primary-500"
    >
      {/* 预览图 */}
      <div className="relative aspect-square bg-gradient-to-br from-surface-100 to-surface-200 overflow-hidden">
        {template.preview_image_url ? (
          <img
            src={template.preview_image_url}
            alt={template.name}
            className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
          />
        ) : (
          <div className="flex items-center justify-center h-full">
            <Palette className="w-12 h-12 text-surface-300" />
          </div>
        )}
        {/* 比例标签 */}
        <div className="absolute top-3 right-3 px-2.5 py-1 rounded-lg bg-black/60 backdrop-blur-sm text-xs font-medium text-white">
          {template.aspect_ratio}
        </div>
        {/* Hover 遮罩 */}
        <div className="absolute inset-0 bg-gradient-to-t from-black/60 via-transparent to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300 flex items-end p-4">
          <span className="text-white text-sm font-medium">开始创作 →</span>
        </div>
      </div>

      {/* 信息 */}
      <div className="p-4">
        <h3 className="font-semibold text-surface-900 mb-1">{template.name}</h3>
        <p className="text-sm text-surface-500 line-clamp-2">{template.description}</p>
        <div className="mt-3 flex items-center gap-2">
          <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-primary-50 text-primary-700 text-xs font-medium">
            {template.model_name}
          </span>
          <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-surface-100 text-surface-600 text-xs">
            {template.model_provider}
          </span>
        </div>
      </div>
    </button>
  );
}

export default function HomePage() {
  const [activeCategory, setActiveCategory] = useState("all");
  const router = useRouter();
  const setTemplate = useCreationStore((s) => s.setTemplate);

  const { data, isLoading } = useQuery({
    queryKey: ["templates", activeCategory],
    queryFn: () => fetchTemplates(activeCategory),
  });

  const handleSelectTemplate = (template: TemplateSummary) => {
    setTemplate(template);
    router.push(`/create/${template.slug}`);
  };

  return (
    <div className="min-h-screen">
      {/* 顶部 */}
      <header className="border-b border-surface-200 bg-white/80 backdrop-blur-xl sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="w-9 h-9 rounded-xl bg-gradient-to-br from-primary-500 to-primary-700 flex items-center justify-center">
              <Sparkles className="w-5 h-5 text-white" />
            </div>
            <div>
              <h1 className="text-lg font-bold text-surface-900">PromptCanvas</h1>
              <p className="text-xs text-surface-500">AI 生图工作室</p>
            </div>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-6 py-8">
        {/* 标题区 */}
        <div className="text-center mb-10 animate-fade-in">
          <h2 className="text-3xl font-bold text-surface-900 mb-3">
            选择创作模板
          </h2>
          <p className="text-surface-500 max-w-lg mx-auto">
            每个模板内置了不同的风格预设和生图参数，选择一个适合你创作意图的模板开始
          </p>
        </div>

        {/* 分类标签 */}
        <div className="flex items-center justify-center gap-2 mb-8 flex-wrap">
          {CATEGORIES.map((cat) => {
            const Icon = cat.icon;
            const isActive = activeCategory === cat.key;
            return (
              <button
                key={cat.key}
                onClick={() => setActiveCategory(cat.key)}
                className={`inline-flex items-center gap-2 px-4 py-2 rounded-xl text-sm font-medium transition-all duration-200 ${
                  isActive
                    ? "bg-primary-600 text-white shadow-md"
                    : "bg-white text-surface-600 border border-surface-200 hover:bg-surface-100 hover:border-surface-300"
                }`}
              >
                <Icon className="w-4 h-4" />
                {cat.label}
              </button>
            );
          })}
        </div>

        {/* 模板网格 */}
        {isLoading ? (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-5">
            {Array.from({ length: 8 }).map((_, i) => (
              <div key={i} className="card overflow-hidden">
                <div className="aspect-square skeleton" />
                <div className="p-4 space-y-2">
                  <div className="h-5 w-2/3 skeleton rounded-lg" />
                  <div className="h-4 w-full skeleton rounded-lg" />
                  <div className="h-4 w-1/2 skeleton rounded-lg" />
                </div>
              </div>
            ))}
          </div>
        ) : (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-5 animate-slide-up">
            {data?.templates.map((template) => (
              <TemplateCard
                key={template.id}
                template={template}
                onSelect={() => handleSelectTemplate(template)}
              />
            ))}
          </div>
        )}

        {data?.templates.length === 0 && !isLoading && (
          <div className="text-center py-16 text-surface-400">
            <Palette className="w-16 h-16 mx-auto mb-4 opacity-50" />
            <p className="text-lg">暂无模板</p>
            <p className="text-sm mt-1">请先运行种子数据导入</p>
          </div>
        )}
      </main>
    </div>
  );
}
