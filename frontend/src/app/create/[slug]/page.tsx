/** 创作页面 - 完整的创作流程 */
"use client";

import { useEffect, useCallback } from "react";
import { useParams, useRouter } from "next/navigation";
import { useQuery } from "@tanstack/react-query";
import { fetchTemplate, createSession, type TemplateDetail } from "@/lib/api";
import { useCreationStore } from "@/store/creation";
import { useCreationFlow } from "@/hooks/useCreationFlow";
import { CreationWorkspace } from "@/components/creation/CreationWorkspace";
import { ArrowLeft, Sparkles } from "lucide-react";

export default function CreatePage() {
  const params = useParams();
  const router = useRouter();
  const slug = params.slug as string;
  const store = useCreationStore();
  const flow = useCreationFlow();

  // 获取模板详情
  const { data: template } = useQuery<TemplateDetail>({
    queryKey: ["template", slug],
    queryFn: () => fetchTemplate(slug),
    enabled: !!slug,
  });

  // 创建会话并连接 WebSocket
  useEffect(() => {
    if (!template || store.sessionId) return;

    const initSession = async () => {
      try {
        const session = await createSession(template.id);
        store.setSessionId(session.id);

        // 连接 WebSocket
        flow.connect();

        // 设置模板信息
        setTimeout(() => {
          flow.connect();
        }, 200);
      } catch (err) {
        console.error("创建会话失败:", err);
        store.setError("创建会话失败，请返回重试");
      }
    };

    initSession();
  }, [template]);

  // 发送模板配置到后端
  const sendTemplateConfig = useCallback(() => {
    if (!template || !flow.isConnected) return;
    flow.connect();
    // 模板信息通过后续的 polish/generate 流程中使用
  }, [template, flow]);

  // 如果还没有选择模板，返回首页
  if (!store.selectedTemplate && !template) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <p className="text-surface-500 mb-4">未选择模板</p>
          <button onClick={() => router.push("/")} className="btn-primary">
            返回模板画廊
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-surface-50">
      {/* 顶部导航 */}
      <header className="border-b border-surface-200 bg-white/80 backdrop-blur-xl sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-6 py-3 flex items-center justify-between">
          <button
            onClick={() => router.push("/")}
            className="btn-ghost text-sm"
          >
            <ArrowLeft className="w-4 h-4" />
            返回模板
          </button>

          <div className="flex items-center gap-3">
            <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-primary-500 to-primary-700 flex items-center justify-center">
              <Sparkles className="w-4 h-4 text-white" />
            </div>
            <span className="font-semibold text-surface-900">PromptCanvas</span>
          </div>

          <div className="w-20" />
        </div>
      </header>

      {/* 创作主界面 */}
      <main className="max-w-7xl mx-auto px-6 py-6">
        {template && <CreationWorkspace template={template} />}
      </main>
    </div>
  );
}
