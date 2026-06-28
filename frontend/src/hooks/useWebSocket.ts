/** WebSocket 连接管理 Hook */
"use client";

import { useEffect, useRef, useCallback } from "react";
import { SessionWebSocket, type WSMessage } from "@/lib/ws";
import { useCreationStore } from "@/store/creation";

export function useWebSocket(sessionId: string | null) {
  const wsRef = useRef<SessionWebSocket | null>(null);
  const store = useCreationStore();

  const connect = useCallback(() => {
    if (!sessionId) return;

    if (wsRef.current) {
      wsRef.current.disconnect();
    }

    const ws = new SessionWebSocket(sessionId);

    ws.onMessage((msg: WSMessage) => {
      switch (msg.type) {
        case "connected":
          store.setConnected(true);
          break;

        case "status":
          store.setStatusMessage(msg.message as string);
          if (msg.stage === "polishing") store.setStage("polishing");
          if (msg.stage === "generating") store.setStage("generating");
          if (msg.stage === "completed") store.setStage("completed");
          break;

        case "polish_result":
          store.setPolishResult(
            msg.polished_prompt as string,
            msg.original_prompt as string,
            msg.changes_summary as string[],
            msg.missing_dimensions as string[],
          );
          break;

        case "integration_result":
          store.setCurrentPrompt(msg.integrated_prompt as string);
          store.setClassifiedChanges(
            (msg.changes as Array<{
              type: string;
              target_element: string;
              new_value: string;
              confidence: number;
            }>) || [],
          );
          break;

        case "generation_complete":
          const iterNum = msg.iteration_number as number;
          store.setCurrentImage(msg.image_url as string, iterNum);
          store.addIteration({
            iterationNumber: iterNum,
            imageUrl: msg.image_url as string,
            prompt: store.currentPrompt || "",
          });
          break;

        case "generation_status":
          store.setStatusMessage(
            `生成中... (预计 ${msg.estimated_seconds} 秒)`,
          );
          break;

        case "error":
          store.setError(msg.message as string);
          break;
      }
    });

    ws.connect();
    wsRef.current = ws;
  }, [sessionId, store]);

  const disconnect = useCallback(() => {
    wsRef.current?.disconnect();
    wsRef.current = null;
    store.setConnected(false);
  }, [store]);

  const send = useCallback(
    (type: string, payload: Record<string, unknown> = {}) => {
      wsRef.current?.send(type, payload);
    },
    [],
  );

  useEffect(() => {
    return () => {
      wsRef.current?.disconnect();
    };
  }, []);

  return { connect, disconnect, send, isConnected: store.isConnected };
}
