from sqlalchemy.orm import Session

from app.db.models import Task, TaskOutput
from app.domain.models import GeneratedOutput, OutputType, TaskStatus
from app.repositories.task_repository import task_repository
from app.schemas.tasks import TaskCreateRequest
from app.services.task_mapper import output_to_record, task_to_record
from app.services.text_generation_service import text_generation_service
from app.services.workflow_service import workflow_service


class TaskPersistenceService:
    def list_tasks(self, db: Session):
        return [task_to_record(task) for task in task_repository.list_tasks(db)]

    def create_task(self, db: Session, payload: TaskCreateRequest):
        task = Task(
            project_id=payload.project_id,
            task_type=payload.task_type.value,
            status=TaskStatus.QUEUED.value,
            input_payload=payload.input.model_dump(),
            options_payload=payload.options.model_dump(),
            result_summary={},
            error_payload={},
        )
        task_repository.create_task(db, task)
        outputs = self._build_placeholder_outputs(task.id, payload)
        task_repository.replace_outputs(db, task.id, outputs)
        workflow_service.create_run(db, task.id, payload.task_type)
        return task_to_record(task)

    def get_task(self, db: Session, task_id: str):
        task = task_repository.get_task(db, task_id)
        if task is None:
            return None
        return task_to_record(task)

    def get_outputs(self, db: Session, task_id: str):
        outputs = task_repository.list_outputs(db, task_id)
        return [output_to_record(output) for output in outputs]

    def _build_placeholder_outputs(self, task_id: str, payload: TaskCreateRequest) -> list[TaskOutput]:
        generated_outputs: list[GeneratedOutput] = []
        if payload.options.generate_text:
            generated_outputs.extend(text_generation_service.generate_outputs(task_id, payload.input))
        if payload.options.generate_images:
            generated_outputs.append(
                GeneratedOutput(
                    id=f"{task_id}_image_scene",
                    task_id=task_id,
                    output_type=OutputType.IMAGE,
                    label="场景图占位",
                    content_url="/placeholder/scene-image.png",
                )
            )
            if payload.options.generate_clean_image:
                generated_outputs.append(
                    GeneratedOutput(
                        id=f"{task_id}_image_clean",
                        task_id=task_id,
                        output_type=OutputType.IMAGE,
                        label="纯净图占位",
                        content_url="/placeholder/clean-image.png",
                    )
                )
            if payload.options.generate_dimension_image:
                generated_outputs.append(
                    GeneratedOutput(
                        id=f"{task_id}_image_dimension",
                        task_id=task_id,
                        output_type=OutputType.IMAGE,
                        label="尺寸图占位",
                        content_url="/placeholder/dimension-image.png",
                    )
                )
        if payload.options.generate_video:
            generated_outputs.append(
                GeneratedOutput(
                    id=f"{task_id}_video_showcase",
                    task_id=task_id,
                    output_type=OutputType.VIDEO,
                    label="视频占位",
                    content_url="/placeholder/showcase-video.mp4",
                )
            )
        return [self._to_db_output(output) for output in generated_outputs]

    def _to_db_output(self, output: GeneratedOutput) -> TaskOutput:
        return TaskOutput(
            task_id=output.task_id,
            output_type=output.output_type.value,
            label=output.label,
            content_text=output.content_text,
            content_url=output.content_url,
        )


task_persistence_service = TaskPersistenceService()
