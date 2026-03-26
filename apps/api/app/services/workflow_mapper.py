from app.db.models import WorkflowNode, WorkflowRun
from app.domain.models import NodeStatus, TaskStatus, WorkflowNodeRecord, WorkflowRunRecord


def workflow_node_to_record(node: WorkflowNode) -> WorkflowNodeRecord:
    return WorkflowNodeRecord(
        id=node.id,
        workflow_run_id=node.workflow_run_id,
        node_code=node.node_code,
        node_type=node.node_type,
        status=NodeStatus(node.status),
    )


def workflow_run_to_record(run: WorkflowRun, nodes: list[WorkflowNode]) -> WorkflowRunRecord:
    return WorkflowRunRecord(
        id=run.id,
        task_id=run.task_id,
        status=TaskStatus(run.status),
        nodes=[workflow_node_to_record(node) for node in nodes],
    )
