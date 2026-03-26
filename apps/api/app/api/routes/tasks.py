from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.tasks import (
    TaskCreateRequest,
    TaskCreateResponse,
    TaskExecutionLogsResponse,
    TaskListResponse,
    TaskOutputsResponse,
    TaskWorkflowResponse,
    WorkflowNodeDetailResponse,
)
from app.services.task_dispatcher import task_dispatcher
from app.services.task_persistence_service import task_persistence_service
from app.services.workflow_service import workflow_service

router = APIRouter()


@router.get("", response_model=TaskListResponse)
async def list_tasks(db: Session = Depends(get_db)) -> TaskListResponse:
    return TaskListResponse(items=task_persistence_service.list_tasks(db))


@router.post("", response_model=TaskCreateResponse)
async def create_task(payload: TaskCreateRequest, db: Session = Depends(get_db)) -> TaskCreateResponse:
    task = task_persistence_service.create_task(db, payload)
    task_dispatcher.dispatch(task.id)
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


@router.get("/{task_id}/workflow/nodes/{node_code}", response_model=WorkflowNodeDetailResponse)
async def get_task_workflow_node(task_id: str, node_code: str, db: Session = Depends(get_db)) -> WorkflowNodeDetailResponse:
    task = task_persistence_service.get_task(db, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    node = workflow_service.get_node_for_task(db, task_id, node_code)
    if node is None:
        raise HTTPException(status_code=404, detail="Workflow node not found")
    return node


@router.get("/{task_id}/logs", response_model=TaskExecutionLogsResponse)
async def get_task_logs(task_id: str, db: Session = Depends(get_db)) -> TaskExecutionLogsResponse:
    task = task_persistence_service.get_task(db, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return TaskExecutionLogsResponse(task_id=task_id, items=workflow_service.get_logs_for_task(db, task_id))
