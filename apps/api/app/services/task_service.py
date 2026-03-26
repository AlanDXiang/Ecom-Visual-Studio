from itertools import count

from app.domain.models import GeneratedOutput, OutputType, TaskRecord, TaskStatus
from app.schemas.tasks import TaskCreateRequest

_task_counter = count(1)


class TaskService:
    def __init__(self) -> None:
        self._tasks: dict[str, TaskRecord] = {}
        self._outputs: dict[str, list[GeneratedOutput]] = {}

    def list_tasks(self) -> list[TaskRecord]:
        return list(self._tasks.values())

    def create_task(self, payload: TaskCreateRequest) -> TaskRecord:
        task_id = f"task_{next(_task_counter):04d}"
        task = TaskRecord(
            id=task_id,
            project_id=payload.project_id,
            task_type=payload.task_type,
            status=TaskStatus.QUEUED,
            input=payload.input,
            options=payload.options,
        )
        self._tasks[task_id] = task
        self._outputs[task_id] = self._build_placeholder_outputs(task_id, payload)
        return task

    def get_task(self, task_id: str) -> TaskRecord | None:
        return self._tasks.get(task_id)

    def get_outputs(self, task_id: str) -> list[GeneratedOutput]:
        return self._outputs.get(task_id, [])

    def _build_placeholder_outputs(
        self,
        task_id: str,
        payload: TaskCreateRequest,
    ) -> list[GeneratedOutput]:
        outputs: list[GeneratedOutput] = []
        if payload.options.generate_text:
            outputs.append(
                GeneratedOutput(
                    id=f"{task_id}_text_01",
                    task_id=task_id,
                    output_type=OutputType.TEXT,
                    label="标题草稿",
                    content_text="这里将返回文本生成结果。",
                )
            )
        if payload.options.generate_images:
            outputs.append(
                GeneratedOutput(
                    id=f"{task_id}_image_01",
                    task_id=task_id,
                    output_type=OutputType.IMAGE,
                    label="场景图占位",
                    content_url="/placeholder/scene-image.png",
                )
            )
        if payload.options.generate_video:
            outputs.append(
                GeneratedOutput(
                    id=f"{task_id}_video_01",
                    task_id=task_id,
                    output_type=OutputType.VIDEO,
                    label="视频占位",
                    content_url="/placeholder/showcase-video.mp4",
                )
            )
        return outputs


task_service = TaskService()

