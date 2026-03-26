from pydantic import BaseModel, Field

from app.domain.models import (
    GeneratedOutput,
    NodeStatus,
    TaskInput,
    TaskOptions,
    TaskRecord,
    TaskStatus,
    TaskType,
    WorkflowNodeRecord,
    WorkflowRunRecord,
)


class TaskCreateRequest(BaseModel):
    project_id: str | None = None
    task_type: TaskType = TaskType.BUNDLE_GENERATE
    input: TaskInput
    options: TaskOptions = Field(default_factory=TaskOptions)


class TaskCreateResponse(BaseModel):
    task: TaskRecord


class TaskListResponse(BaseModel):
    items: list[TaskRecord]


class TaskOutputsResponse(BaseModel):
    task_id: str
    status: TaskStatus
    outputs: list[GeneratedOutput]


class TaskWorkflowResponse(BaseModel):
    task_id: str
    workflow: WorkflowRunRecord | None = None


class WorkflowNodeDetailResponse(BaseModel):
    task_id: str
    node: WorkflowNodeRecord
    input_payload: dict = Field(default_factory=dict)
    output_payload: dict = Field(default_factory=dict)
    error_payload: dict = Field(default_factory=dict)
    started_at: str | None = None
    finished_at: str | None = None


class TaskExecutionLogEntry(BaseModel):
    node_code: str
    node_type: str
    status: NodeStatus
    message: str
    started_at: str | None = None
    finished_at: str | None = None
    error_message: str | None = None


class TaskExecutionLogsResponse(BaseModel):
    task_id: str
    items: list[TaskExecutionLogEntry]
