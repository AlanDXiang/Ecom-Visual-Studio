from datetime import datetime

from sqlalchemy.orm import Session

from app.db.models import WorkflowNode
from app.db.session import SessionLocal
from app.domain.models import NodeStatus, TaskInput, TaskOptions, TaskStatus
from app.repositories.task_repository import task_repository
from app.repositories.workflow_repository import workflow_repository
from app.services.image_generation_service import image_generation_service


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
            task_input = TaskInput.model_validate(task.input_payload)
            task_options = TaskOptions.model_validate(task.options_payload)
            for node in nodes:
                self._run_node(db, node, task_input, task_options)

            task.status = TaskStatus.SUCCEEDED.value
            task.finished_at = datetime.utcnow()
            workflow_run.status = TaskStatus.SUCCEEDED.value
            workflow_run.finished_at = datetime.utcnow()
            db.commit()
        except Exception as exc:
            self._mark_failed(task_id, str(exc))
        finally:
            db.close()

    def _run_node(self, db: Session, node: WorkflowNode, task_input: TaskInput, task_options: TaskOptions) -> None:
        node.status = NodeStatus.RUNNING.value
        node.started_at = datetime.utcnow()
        db.commit()

        node.output_payload = self._build_node_payload(node.node_code, task_input, task_options)
        node.status = NodeStatus.SUCCEEDED.value
        node.finished_at = datetime.utcnow()
        db.commit()

    def _build_node_payload(self, node_code: str, task_input: TaskInput, task_options: TaskOptions) -> dict:
        if node_code == "validate_input":
            return {
                "message": "input validated",
                "has_text": bool(task_input.title_hint or task_input.description),
                "has_images": bool(task_input.source_image_ids),
            }
        if node_code == "generate_listing_text":
            return {
                "message": "generated listing text",
                "platform": task_input.platform,
                "language": task_input.language,
            }
        if node_code in {"generate_scene_images", "generate_clean_image", "generate_dimension_image"}:
            payload = image_generation_service.build_node_payload(node_code, task_input, task_options)
            payload["completed_at"] = datetime.utcnow().isoformat()
            return payload
        if node_code == "generate_showcase_video":
            return {
                "message": "generated showcase video",
                "duration_seconds": 5,
                "ratio": task_options.output_ratio,
            }
        if node_code == "aggregate_outputs":
            return {
                "message": "aggregated outputs",
                "includes_text": task_options.generate_text,
                "includes_images": task_options.generate_images,
                "includes_video": task_options.generate_video,
            }
        return {
            "message": f"{node_code} completed",
            "completed_at": datetime.utcnow().isoformat(),
        }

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
