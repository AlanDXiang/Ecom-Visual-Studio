from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.tasks import (
    TaskCreateRequest,
    TaskCreateResponse,
    TaskListResponse,
    TaskOutputsResponse,
    TaskWorkflowResponse,
)
from app.services.task_execution_service import task_execution_service
from app.services.task_persistence_service import task_persistence_service
from app.services.workflow_service import workflow_service

router = APIRouter()


@router.get("", response_model=TaskListResponse)
async def list_tasks(db: Session = Depends(get_db)) -> TaskListResponse:
    return TaskListResponse(items=task_persistence_service.list_tasks(db))


@router.post("", response_model=TaskCreateResponse)
async def create_task(
    payload: TaskCreateRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
) -> TaskCreateResponse:
    task = task_persistence_service.create_task(db, payload)
    background_tasks.add_task(task_execution_service.process_task, task.id)
    return TaskCreateResponse(task=task)


@router.get("/{task_id}", response_model=TaskCreateResponse)
async def get_task(task_id: str, db: Session = Depends(get_db)) -> TaskCreateResponse:
    task = task_persistence_service.get_task(db, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return TaskCreateResponse(task=task)


@router.get("/{task_id}/outputs", response_model=TaskOutputsResponse)
async def get_task_outputs(task_id: str, db: Session = Depends(get_db)) -> TaskOutputsResponse:
    task = task_persistence_service.get_task(db, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return TaskOutputsResponse(task_id=task_id, status=task.status, outputs=task_persistence_service.get_outputs(db, task_id))


@router.get("/{task_id}/workflow", response_model=TaskWorkflowResponse)
async def get_task_workflow(task_id: str, db: Session = Depends(get_db)) -> TaskWorkflowResponse:
    task = task_persistence_service.get_task(db, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return TaskWorkflowResponse(task_id=task_id, workflow=workflow_service.get_run_for_task(db, task_id))
