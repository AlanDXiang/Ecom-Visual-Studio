from fastapi import APIRouter, HTTPException

from app.schemas.tasks import (
    TaskCreateRequest,
    TaskCreateResponse,
    TaskListResponse,
    TaskOutputsResponse,
)
from app.services.task_service import task_service

router = APIRouter()


@router.get("", response_model=TaskListResponse)
async def list_tasks() -> TaskListResponse:
    return TaskListResponse(items=task_service.list_tasks())


@router.post("", response_model=TaskCreateResponse)
async def create_task(payload: TaskCreateRequest) -> TaskCreateResponse:
    return TaskCreateResponse(task=task_service.create_task(payload))


@router.get("/{task_id}", response_model=TaskCreateResponse)
async def get_task(task_id: str) -> TaskCreateResponse:
    task = task_service.get_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return TaskCreateResponse(task=task)


@router.get("/{task_id}/outputs", response_model=TaskOutputsResponse)
async def get_task_outputs(task_id: str) -> TaskOutputsResponse:
    task = task_service.get_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return TaskOutputsResponse(task_id=task_id, status=task.status, outputs=task_service.get_outputs(task_id))

