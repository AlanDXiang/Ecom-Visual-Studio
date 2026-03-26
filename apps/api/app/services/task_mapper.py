from app.db.models import Task, TaskOutput
from app.domain.models import GeneratedOutput, OutputType, TaskInput, TaskOptions, TaskRecord, TaskStatus, TaskType


def task_to_record(task: Task) -> TaskRecord:
    return TaskRecord(
        id=task.id,
        project_id=task.project_id,
        task_type=TaskType(task.task_type),
        status=TaskStatus(task.status),
        input=TaskInput.model_validate(task.input_payload),
        options=TaskOptions.model_validate(task.options_payload),
    )


def output_to_record(output: TaskOutput) -> GeneratedOutput:
    return GeneratedOutput(
        id=output.id,
        task_id=output.task_id,
        output_type=OutputType(output.output_type),
        label=output.label,
        content_text=output.content_text,
        content_url=output.content_url,
    )
