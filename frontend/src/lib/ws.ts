/** WebSocket 客户端 */

const WS_BASE = process.env.NEXT_PUBLIC_WS_URL || "ws://localhost:8000";

export type WSMessageType =
  | "connected"
  | "status"
  | "polish_result"
  | "integration_result"
  | "generation_status"
  | "generation_complete"
  | "error";

export interface WSMessage {
  type: WSMessageType;
  [key: string]: unknown;
}

export type MessageHandler = (msg: WSMessage) => void;

export class SessionWebSocket {
  private ws: WebSocket | null = null;
  private sessionId: string;
  private handlers: Set<MessageHandler> = new Set();
  private reconnectTimer: ReturnType<typeof setTimeout> | null = null;
  private isManualClose = false;

  constructor(sessionId: string) {
    this.sessionId = sessionId;
  }

  connect(): void {
    if (this.ws?.readyState === WebSocket.OPEN) return;

    this.isManualClose = false;
    const url = `${WS_BASE}/ws/session/${this.sessionId}`;
    this.ws = new WebSocket(url);

    this.ws.onopen = () => {
      console.log(`[WS] 已连接: session=${this.sessionId}`);
    };

    this.ws.onmessage = (event) => {
      try {
        const msg: WSMessage = JSON.parse(event.data);
        this.handlers.forEach((h) => h(msg));
      } catch (e) {
        console.error("[WS] 消息解析失败:", e);
      }
    };

    this.ws.onclose = (event) => {
      console.log(`[WS] 已断开: code=${event.code}`);
      if (!this.isManualClose) {
        this.reconnectTimer = setTimeout(() => this.connect(), 3000);
      }
    };

    this.ws.onerror = (error) => {
      console.error("[WS] 连接错误:", error);
    };
  }

  disconnect(): void {
    this.isManualClose = true;
    if (this.reconnectTimer) {
      clearTimeout(this.reconnectTimer);
      this.reconnectTimer = null;
    }
    this.ws?.close();
    this.ws = null;
  }

  send(type: string, payload: Record<string, unknown> = {}): void {
    if (this.ws?.readyState === WebSocket.OPEN) {
      this.ws.send(JSON.stringify({ type, payload }));
    } else {
      console.warn("[WS] 未连接，无法发送消息");
    }
  }

  onMessage(handler: MessageHandler): () => void {
    this.handlers.add(handler);
    return () => this.handlers.delete(handler);
  }
}
