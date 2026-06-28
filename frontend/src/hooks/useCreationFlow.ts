/** 创作流程状态机 Hook */
"use client";

import { useCallback } from "react";
import { useCreationStore } from "@/store/creation";
import { useWebSocket } from "@/hooks/useWebSocket";

export function useCreationFlow() {
  const store = useCreationStore();
  const { send, connect, isConnected } = useWebSocket(store.sessionId);

  /** 初始化创作流程：连接 WebSocket */
  const startCreation = useCallback(
    async (sessionId: string) => {
      store.setSessionId(sessionId);
      // connect 会在 sessionId 变化时触发
    },
    [store],
  );

  /** 提交原始提示词进行润色 */
  const submitForPolish = useCallback(
    (rawPrompt: string) => {
      if (!rawPrompt.trim()) return;
      store.setRawPrompt(rawPrompt);
      store.setLoading(true);
      send("polish_prompt", { raw_prompt: rawPrompt });
    },
    [send, store],
  );

  /** 确认润色结果 */
  const confirmPolish = useCallback(
    (polishedPrompt: string) => {
      store.setCurrentPrompt(polishedPrompt);
      send("confirm_polish", { polished_prompt: polishedPrompt, accepted: true });
    },
    [send, store],
  );

  /** 触发生图 */
  const generateImage = useCallback(
    (overrides?: Record<string, unknown>) => {
      store.setStage("generating");
      store.setLoading(true);
      store.setError(null);
      send("generate_image", { overrides });
    },
    [send, store],
  );

  /** 提交修改意见 */
  const submitModification = useCallback(
    (modification: string) => {
      if (!modification.trim()) return;
      store.setLoading(true);
      store.setError(null);
      send("modify", { modification_request: modification });
    },
    [send, store],
  );

  /** 接受结果 */
  const acceptResult = useCallback(() => {
    send("accept_result", { iteration_number: store.iterationNumber });
    store.setStage("completed");
  }, [send, store]);

  /** 重新开始 */
  const resetFlow = useCallback(() => {
    store.reset();
  }, [store]);

  return {
    // 状态
    stage: store.stage,
    isLoading: store.isLoading,
    error: store.error,
    isConnected,
    rawPrompt: store.rawPrompt,
    polishedPrompt: store.polishedPrompt,
    currentPrompt: store.currentPrompt,
    polishChanges: store.polishChanges,
    missingDimensions: store.missingDimensions,
    currentImageUrl: store.currentImageUrl,
    iterationNumber: store.iterationNumber,
    iterationHistory: store.iterationHistory,
    classifiedChanges: store.classifiedChanges,
    statusMessage: store.statusMessage,

    // 操作
    startCreation,
    submitForPolish,
    confirmPolish,
    generateImage,
    submitModification,
    acceptResult,
    resetFlow,
    connect,
  };
}
