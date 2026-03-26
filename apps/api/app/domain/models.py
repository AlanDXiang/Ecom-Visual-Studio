from enum import StrEnum

from pydantic import BaseModel, Field


class TaskType(StrEnum):
    TEXT_GENERATE = "text_generate"
    IMAGE_GENERATE = "image_generate"
    VIDEO_GENERATE = "video_generate"
    BUNDLE_GENERATE = "bundle_generate"


class TaskStatus(StrEnum):
    DRAFT = "draft"
    QUEUED = "queued"
    RUNNING = "running"
    PARTIALLY_SUCCEEDED = "partially_succeeded"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELLED = "cancelled"


class NodeStatus(StrEnum):
    PENDING = "pending"
    READY = "ready"
    RUNNING = "running"
    RETRYING = "retrying"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    SKIPPED = "skipped"


class OutputType(StrEnum):
    TEXT = "text"
    IMAGE = "image"
    VIDEO = "video"


class TaskInput(BaseModel):
    title_hint: str | None = None
    description: str | None = None
    category: str | None = None
    platform: str | None = None
    language: str | None = None
    target_audience: str | None = None
    selling_points: list[str] = Field(default_factory=list)
    source_image_ids: list[str] = Field(default_factory=list)
    dimensions: dict[str, str] = Field(default_factory=dict)


class TaskOptions(BaseModel):
    generate_text: bool = True
    generate_images: bool = True
    generate_clean_image: bool = True
    generate_dimension_image: bool = True
    generate_video: bool = False
    image_scene_count: int = 4
    output_ratio: str = "1:1"
    mode: str = "quick"


class TaskRecord(BaseModel):
    id: str
    project_id: str | None = None
    task_type: TaskType
    status: TaskStatus
    input: TaskInput
    options: TaskOptions


class GeneratedOutput(BaseModel):
    id: str
    task_id: str
    output_type: OutputType
    label: str
    content_text: str | None = None
    content_url: str | None = None


class WorkflowNodeRecord(BaseModel):
    id: str
    workflow_run_id: str
    node_code: str
    node_type: str
    status: NodeStatus


class WorkflowRunRecord(BaseModel):
    id: str
    task_id: str
    status: TaskStatus
    nodes: list[WorkflowNodeRecord] = Field(default_factory=list)
