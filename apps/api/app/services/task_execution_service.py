from datetime import datetime

from sqlalchemy.orm import Session

from app.db.models import Task, WorkflowNode, WorkflowRun
from app.db.session import SessionLocal
from app.domain.models import NodeStatus, TaskStatus
from app.repositories.task_repository import task_repository
from app.repositories.workflow_repository import workflow_repository


class TaskExecutionService:
    def process_task(self, task_id: str) -> None:
        db = SessionLocal()
        try:
            task = task_repository.get_task(db, task_id)
            workflow_run = workflow_repository.get_run_by_task_id(db, task_id)
            if task is None or workflow_run is None:
                return

            task.status = TaskStatus.RUNNING.value
            task.started_at = datetime.utcnow()
            workflow_run.status = TaskStatus.RUNNING.value
            db.commit()

            nodes = workflow_repository.list_nodes(db, workflow_run.id)
            for node in nodes:
                self._run_node(db, node)

            task.status = TaskStatus.SUCCEEDED.value
            task.finished_at = datetime.utcnow()
            workflow_run.status = TaskStatus.SUCCEEDED.value
            workflow_run.finished_at = datetime.utcnow()
            db.commit()
        except Exception as exc:
            self._mark_failed(task_id, str(exc))
        finally:
            db.close()

    def _run_node(self, db: Session, node: WorkflowNode) -> None:
        node.status = NodeStatus.RUNNING.value
        node.started_at = datetime.utcnow()
        db.commit()

        node.output_payload = {
            "message": f"{node.node_code} completed",
            "completed_at": datetime.utcnow().isoformat(),
        }
        node.status = NodeStatus.SUCCEEDED.value
        node.finished_at = datetime.utcnow()
        db.commit()

    def _mark_failed(self, task_id: str, error_message: str) -> None:
        db = SessionLocal()
        try:
            task = task_repository.get_task(db, task_id)
            workflow_run = workflow_repository.get_run_by_task_id(db, task_id)
            if task is not None:
                task.status = TaskStatus.FAILED.value
                task.error_payload = {"message": error_message}
                task.finished_at = datetime.utcnow()
            if workflow_run is not None:
                workflow_run.status = TaskStatus.FAILED.value
                workflow_run.finished_at = datetime.utcnow()
                nodes = workflow_repository.list_nodes(db, workflow_run.id)
                for node in nodes:
                    if node.status in {NodeStatus.PENDING.value, NodeStatus.RUNNING.value}:
                        node.status = NodeStatus.FAILED.value
                        node.error_payload = {"message": error_message}
            db.commit()
        finally:
            db.close()


task_execution_service = TaskExecutionService()
