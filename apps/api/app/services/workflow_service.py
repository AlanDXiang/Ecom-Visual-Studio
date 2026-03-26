from uuid import uuid4

from sqlalchemy.orm import Session

from app.db.models import WorkflowDefinition, WorkflowNode, WorkflowRun
from app.domain.models import NodeStatus, TaskStatus, TaskType
from app.repositories.workflow_repository import workflow_repository
from app.services.workflow_mapper import workflow_node_to_detail, workflow_nodes_to_logs, workflow_run_to_record
from app.services.workflow_templates import (
    BUNDLE_WORKFLOW_TEMPLATE,
    IMAGE_WORKFLOW_TEMPLATE,
    TEXT_WORKFLOW_TEMPLATE,
    VIDEO_WORKFLOW_TEMPLATE,
)


class WorkflowService:
    def ensure_definition(self, db: Session, task_type: TaskType) -> WorkflowDefinition:
        template = self._get_template(task_type)
        definition = workflow_repository.get_definition_by_code(db, template["code"])
        if definition is not None:
            return definition

        definition = WorkflowDefinition(
            id=str(uuid4()),
            code=template["code"],
            name=template["name"],
            version=template["version"],
            definition_json=template,
            is_active=True,
        )
        return workflow_repository.create_definition(db, definition)

    def create_run(self, db: Session, task_id: str, task_type: TaskType):
        definition = self.ensure_definition(db, task_type)
        workflow_run = WorkflowRun(
            id=str(uuid4()),
            task_id=task_id,
            workflow_definition_id=definition.id,
            status=TaskStatus.QUEUED.value,
            context_payload={},
        )
        workflow_repository.create_run(db, workflow_run)
        nodes = [
            WorkflowNode(
                id=str(uuid4()),
                workflow_run_id=workflow_run.id,
                node_code=node["node_code"],
                node_type=node["node_type"],
                status=NodeStatus.PENDING.value,
                input_payload={},
                output_payload={},
                error_payload={},
                retry_count=0,
            )
            for node in definition.definition_json["nodes"]
        ]
        workflow_repository.create_nodes(db, nodes)
        return workflow_run_to_record(workflow_run, nodes)

    def get_run_for_task(self, db: Session, task_id: str):
        run = workflow_repository.get_run_by_task_id(db, task_id)
        if run is None:
            return None
        nodes = workflow_repository.list_nodes(db, run.id)
        return workflow_run_to_record(run, nodes)

    def get_node_for_task(self, db: Session, task_id: str, node_code: str):
        run = workflow_repository.get_run_by_task_id(db, task_id)
        if run is None:
            return None
        node = workflow_repository.get_node(db, run.id, node_code)
        if node is None:
            return None
        return workflow_node_to_detail(task_id, node)

    def get_logs_for_task(self, db: Session, task_id: str):
        run = workflow_repository.get_run_by_task_id(db, task_id)
        if run is None:
            return []
        nodes = workflow_repository.list_nodes(db, run.id)
        return workflow_nodes_to_logs(nodes)

    def _get_template(self, task_type: TaskType) -> dict:
        if task_type == TaskType.TEXT_GENERATE:
            return TEXT_WORKFLOW_TEMPLATE
        if task_type == TaskType.IMAGE_GENERATE:
            return IMAGE_WORKFLOW_TEMPLATE
        if task_type == TaskType.VIDEO_GENERATE:
            return VIDEO_WORKFLOW_TEMPLATE
        return BUNDLE_WORKFLOW_TEMPLATE


workflow_service = WorkflowService()
