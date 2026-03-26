from app.domain.models import GeneratedOutput, OutputType, TaskInput, TaskOptions
from app.schemas.models import VideoGenerationRequest
from app.services.model_gateway import model_gateway


class VideoGenerationService:
    def generate_outputs(self, task_id: str, task_input: TaskInput, task_options: TaskOptions) -> list[GeneratedOutput]:
        request = VideoGenerationRequest(
            prompt=self._build_prompt(task_input, task_options),
            duration_seconds=5,
            ratio=task_options.output_ratio,
            reference_asset_ids=task_input.source_image_ids,
            metadata={"category": task_input.category or "general"},
        )
        result = model_gateway.generate_video(request)
        return [
            GeneratedOutput(
                id=f"{task_id}_video_showcase",
                task_id=task_id,
                output_type=OutputType.VIDEO,
                label=f"展示视频{'（fallback）' if result.used_fallback else ''}",
                content_url=result.video_url,
            )
        ]

    def build_node_payload(self, task_input: TaskInput, task_options: TaskOptions) -> dict:
        return {
            "message": "generated showcase video",
            "duration_seconds": 5,
            "ratio": task_options.output_ratio,
            "source_asset_id": task_input.source_image_ids[0] if task_input.source_image_ids else None,
            "category": task_input.category,
        }

    def _build_prompt(self, task_input: TaskInput, task_options: TaskOptions) -> str:
        subject = task_input.title_hint or task_input.description or "商品"
        return f"为商品生成 5 秒展示视频：{subject}，输出比例 {task_options.output_ratio}，强调上架展示和卖点切换。"


video_generation_service = VideoGenerationService()
