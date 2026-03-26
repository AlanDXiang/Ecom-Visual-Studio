from app.db.models import WorkflowNode, WorkflowRun
from app.domain.models import NodeStatus, TaskStatus, WorkflowNodeRecord, WorkflowRunRecord
from app.schemas.tasks import TaskExecutionLogEntry, WorkflowNodeDetailResponse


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


def workflow_node_to_detail(task_id: str, node: WorkflowNode) -> WorkflowNodeDetailResponse:
    return WorkflowNodeDetailResponse(
        task_id=task_id,
        node=workflow_node_to_record(node),
        input_payload=node.input_payload,
        output_payload=node.output_payload,
        error_payload=node.error_payload,
        started_at=node.started_at.isoformat() if node.started_at else None,
        finished_at=node.finished_at.isoformat() if node.finished_at else None,
    )


def workflow_nodes_to_logs(nodes: list[WorkflowNode]) -> list[TaskExecutionLogEntry]:
    return [
        TaskExecutionLogEntry(
            node_code=node.node_code,
            node_type=node.node_type,
            status=NodeStatus(node.status),
            message=str(node.output_payload.get("message", f"{node.node_code} pending")),
            started_at=node.started_at.isoformat() if node.started_at else None,
            finished_at=node.finished_at.isoformat() if node.finished_at else None,
            error_message=node.error_payload.get("message"),
        )
        for node in nodes
    ]
