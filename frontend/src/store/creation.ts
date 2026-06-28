/** Zustand Store - 创作流程状态管理 */
import { create } from "zustand";
import type { TemplateSummary } from "@/lib/api";

export type CreationStage =
  | "selecting"    // 选择模板
  | "drafting"     // 输入提示词
  | "polishing"    // 润色中
  | "reviewing"    // 确认润色
  | "generating"   // 生成中
  | "result"       // 查看结果
  | "completed";   // 已完成

export interface IterationRecord {
  iterationNumber: number;
  imageUrl: string;
  prompt: string;
}

interface CreationState {
  // 模板
  selectedTemplate: TemplateSummary | null;

  // 会话
  sessionId: string | null;

  // 创作阶段
  stage: CreationStage;

  // 提示词
  rawPrompt: string;
  polishedPrompt: string;
  currentPrompt: string;  // 当前 integrated_prompt

  // 润色
  polishChanges: string[];
  missingDimensions: string[];

  // 生图
  currentImageUrl: string | null;
  iterationNumber: number;

  // 迭代历史
  iterationHistory: IterationRecord[];

  // 修改分类
  classifiedChanges: Array<{
    type: string;
    target_element: string;
    new_value: string;
    confidence: number;
  }>;

  // 状态
  isConnected: boolean;
  isLoading: boolean;
  statusMessage: string;
  error: string | null;

  // Actions
  setTemplate: (template: TemplateSummary) => void;
  setSessionId: (id: string) => void;
  setStage: (stage: CreationStage) => void;
  setRawPrompt: (prompt: string) => void;
  setPolishedPrompt: (prompt: string) => void;
  setPolishResult: (polished: string, original: string, changes: string[], dims: string[]) => void;
  setCurrentPrompt: (prompt: string) => void;
  setCurrentImage: (url: string, iteration: number) => void;
  addIteration: (record: IterationRecord) => void;
  setClassifiedChanges: (changes: Array<{
    type: string;
    target_element: string;
    new_value: string;
    confidence: number;
  }>) => void;
  setConnected: (connected: boolean) => void;
  setLoading: (loading: boolean) => void;
  setStatusMessage: (msg: string) => void;
  setError: (error: string | null) => void;
  reset: () => void;
}

const initialState = {
  selectedTemplate: null,
  sessionId: null,
  stage: "selecting" as CreationStage,
  rawPrompt: "",
  polishedPrompt: "",
  currentPrompt: "",
  polishChanges: [],
  missingDimensions: [],
  currentImageUrl: null,
  iterationNumber: 0,
  iterationHistory: [],
  classifiedChanges: [],
  isConnected: false,
  isLoading: false,
  statusMessage: "",
  error: null,
};

export const useCreationStore = create<CreationState>((set) => ({
  ...initialState,

  setTemplate: (template) => set({ selectedTemplate: template, stage: "drafting" }),
  setSessionId: (id) => set({ sessionId: id }),
  setStage: (stage) => set({ stage }),
  setRawPrompt: (prompt) => set({ rawPrompt: prompt }),
  setPolishedPrompt: (prompt) => set({ polishedPrompt: prompt }),
  setPolishResult: (polished, original, changes, dims) =>
    set({
      polishedPrompt: polished,
      rawPrompt: original,
      polishChanges: changes,
      missingDimensions: dims,
      stage: "reviewing",
    }),
  setCurrentPrompt: (prompt) => set({ currentPrompt: prompt }),
  setCurrentImage: (url, iteration) =>
    set({ currentImageUrl: url, iterationNumber: iteration, stage: "result" }),
  addIteration: (record) =>
    set((state) => ({
      iterationHistory: [...state.iterationHistory, record],
    })),
  setClassifiedChanges: (changes) => set({ classifiedChanges: changes }),
  setConnected: (connected) => set({ isConnected: connected }),
  setLoading: (loading) => set({ isLoading: loading }),
  setStatusMessage: (msg) => set({ statusMessage: msg }),
  setError: (error) => set({ error }),
  reset: () => set(initialState),
}));
