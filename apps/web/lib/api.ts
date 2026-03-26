export type TaskStatus =
  | "draft"
  | "queued"
  | "running"
  | "partially_succeeded"
  | "succeeded"
  | "failed"
  | "cancelled";

export type OutputType = "text" | "image" | "video";
export type NodeStatus = "pending" | "ready" | "running" | "retrying" | "succeeded" | "failed" | "skipped";

export type TaskRecord = {
  id: string;
  project_id?: string | null;
  task_type: string;
  status: TaskStatus;
  input: {
    title_hint?: string | null;
    description?: string | null;
    category?: string | null;
    platform?: string | null;
    language?: string | null;
    target_audience?: string | null;
    selling_points: string[];
    source_image_ids: string[];
    dimensions: Record<string, string>;
  };
  options: {
    generate_text: boolean;
    generate_images: boolean;
    generate_clean_image: boolean;
    generate_dimension_image: boolean;
    generate_video: boolean;
    image_scene_count: number;
    output_ratio: string;
    mode: string;
  };
};

export type TaskOutput = {
  id: string;
  task_id: string;
  output_type: OutputType;
  label: string;
  content_text?: string | null;
  content_url?: string | null;
};

export type WorkflowNode = {
  id: string;
  workflow_run_id: string;
  node_code: string;
  node_type: string;
  status: NodeStatus;
};

export type WorkflowRun = {
  id: string;
  task_id: string;
  status: TaskStatus;
  nodes: WorkflowNode[];
};

export type TaskExecutionLog = {
  node_code: string;
  node_type: string;
  status: NodeStatus;
  message: string;
  started_at?: string | null;
  finished_at?: string | null;
  error_message?: string | null;
};

export type AssetRecord = {
  id: string;
  file_name: string;
  mime_type: string;
  asset_type: string;
  storage_provider: string;
  storage_key: string;
  file_size?: number | null;
  public_url: string;
};

export type TemplateRecord = {
  id: string;
  template_type: string;
  category?: string | null;
  title: string;
  summary: string;
  content: Record<string, unknown>;
  enabled: boolean;
};

const API_BASE_URL = process.env.ECOM_API_BASE_URL ?? "http://127.0.0.1:8000";

async function fetchJson<T>(path: string): Promise<T | null> {
  try {
    const response = await fetch(`${API_BASE_URL}${path}`, {
      cache: "no-store",
      headers: {
        Accept: "application/json",
      },
    });

    if (!response.ok) {
      return null;
    }

    return (await response.json()) as T;
  } catch {
    return null;
  }
}

export async function getTasks(): Promise<TaskRecord[]> {
  const data = await fetchJson<{ items: TaskRecord[] }>("/api/tasks");
  return data?.items ?? [];
}

export async function getTask(taskId: string): Promise<TaskRecord | null> {
  const data = await fetchJson<{ task: TaskRecord }>(`/api/tasks/${taskId}`);
  return data?.task ?? null;
}

export async function getTaskOutputs(taskId: string): Promise<TaskOutput[]> {
  const data = await fetchJson<{ outputs: TaskOutput[] }>(`/api/tasks/${taskId}/outputs`);
  return data?.outputs ?? [];
}

export async function getTaskWorkflow(taskId: string): Promise<WorkflowRun | null> {
  const data = await fetchJson<{ workflow: WorkflowRun | null }>(`/api/tasks/${taskId}/workflow`);
  return data?.workflow ?? null;
}

export async function getTaskLogs(taskId: string): Promise<TaskExecutionLog[]> {
  const data = await fetchJson<{ items: TaskExecutionLog[] }>(`/api/tasks/${taskId}/logs`);
  return data?.items ?? [];
}

export async function getAssets(assetIds: string[]): Promise<AssetRecord[]> {
  const results = await Promise.all(
    assetIds.map(async (assetId) => {
      const data = await fetchJson<{ asset: AssetRecord }>(`/api/assets/${assetId}`);
      return data?.asset ?? null;
    })
  );
  return results.filter((item): item is AssetRecord => item !== null);
}

export async function listAssets(assetType?: string): Promise<AssetRecord[]> {
  const query = assetType ? `?asset_type=${encodeURIComponent(assetType)}` : "";
  const data = await fetchJson<{ items: AssetRecord[] }>(`/api/assets${query}`);
  return data?.items ?? [];
}

export async function listTemplates(category?: string, templateType?: string): Promise<TemplateRecord[]> {
  const search = new URLSearchParams();
  if (category) {
    search.set("category", category);
  }
  if (templateType) {
    search.set("template_type", templateType);
  }
  const query = search.size > 0 ? `?${search.toString()}` : "";
  const data = await fetchJson<{ items: TemplateRecord[] }>(`/api/templates${query}`);
  return data?.items ?? [];
}

export function formatTaskTitle(task: TaskRecord): string {
  return task.input.title_hint || task.input.description || task.input.category || task.id;
}

export function formatStatus(status: TaskStatus): string {
  const map: Record<TaskStatus, string> = {
    draft: "草稿",
    queued: "排队中",
    running: "执行中",
    partially_succeeded: "部分完成",
    succeeded: "已完成",
    failed: "失败",
    cancelled: "已取消",
  };
  return map[status] ?? status;
}
