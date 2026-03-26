from pydantic import BaseModel, Field

from app.domain.models import (
    GeneratedOutput,
    TaskInput,
    TaskOptions,
    TaskRecord,
    TaskStatus,
    TaskType,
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
