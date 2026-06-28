/** REST API 客户端 */

const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export interface TemplateSummary {
  id: string;
  slug: string;
  name: string;
  description: string;
  category: string;
  aspect_ratio: string;
  preview_image_url: string;
  model_provider: string;
  model_name: string;
}

export interface TemplateDetail extends TemplateSummary {
  default_params: Record<string, unknown>;
  locked_params: string[];
  prompt_style_guide: string;
}

export interface SessionResponse {
  id: string;
  template_id: string;
  status: string;
  template?: TemplateSummary;
  created_at: string;
  updated_at: string;
  iteration_count: number;
}

export interface IterationResponse {
  id: string;
  session_id: string;
  iteration_number: number;
  user_input: string;
  polished_prompt: string | null;
  integrated_prompt: string | null;
  changes: ClassifiedChange[] | null;
  image_url: string | null;
  image_metadata: Record<string, unknown> | null;
  user_feedback: string | null;
  created_at: string;
}

export interface ClassifiedChange {
  type: string;
  target_element: string;
  new_value: string;
  confidence: number;
}

async function fetchApi<T>(path: string, options?: RequestInit): Promise<T> {
  const url = `${API_BASE}${path}`;
  const res = await fetch(url, {
    headers: { "Content-Type": "application/json", ...options?.headers },
    ...options,
  });

  if (!res.ok) {
    const error = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(error.detail || `API error: ${res.status}`);
  }

  return res.json();
}

// 模板 API
export async function fetchTemplates(category?: string): Promise<{ templates: TemplateSummary[]; total: number }> {
  const params = category && category !== "all" ? `?category=${category}` : "";
  return fetchApi(`/api/templates${params}`);
}

export async function fetchTemplate(slug: string): Promise<TemplateDetail> {
  return fetchApi(`/api/templates/${slug}`);
}

// 会话 API
export async function createSession(templateId: string): Promise<SessionResponse> {
  return fetchApi("/api/sessions", {
    method: "POST",
    body: JSON.stringify({ template_id: templateId }),
  });
}

export async function fetchSession(sessionId: string): Promise<SessionResponse> {
  return fetchApi(`/api/sessions/${sessionId}`);
}

// 迭代 API
export async function fetchIterations(sessionId: string): Promise<{ iterations: IterationResponse[]; total: number }> {
  return fetchApi(`/api/sessions/${sessionId}/iterations`);
}
