from sqlalchemy.orm import Session

from app.db.models import WorkflowDefinition, WorkflowNode, WorkflowRun


class WorkflowRepository:
    def get_definition_by_code(self, db: Session, code: str) -> WorkflowDefinition | None:
        return db.query(WorkflowDefinition).filter(WorkflowDefinition.code == code).first()

    def create_definition(self, db: Session, definition: WorkflowDefinition) -> WorkflowDefinition:
        db.add(definition)
        db.commit()
        db.refresh(definition)
        return definition

    def create_run(self, db: Session, workflow_run: WorkflowRun) -> WorkflowRun:
        db.add(workflow_run)
        db.commit()
        db.refresh(workflow_run)
        return workflow_run

    def create_nodes(self, db: Session, nodes: list[WorkflowNode]) -> list[WorkflowNode]:
        for node in nodes:
            db.add(node)
        db.commit()
        return nodes

    def get_run_by_task_id(self, db: Session, task_id: str) -> WorkflowRun | None:
        return db.query(WorkflowRun).filter(WorkflowRun.task_id == task_id).first()

    def list_nodes(self, db: Session, workflow_run_id: str) -> list[WorkflowNode]:
        return db.query(WorkflowNode).filter(WorkflowNode.workflow_run_id == workflow_run_id).order_by(WorkflowNode.created_at.asc()).all()

    def get_node(self, db: Session, workflow_run_id: str, node_code: str) -> WorkflowNode | None:
        return db.query(WorkflowNode).filter(WorkflowNode.workflow_run_id == workflow_run_id, WorkflowNode.node_code == node_code).first()


workflow_repository = WorkflowRepository()
