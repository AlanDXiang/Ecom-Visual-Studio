from app.domain.models import GeneratedOutput, OutputType, TaskInput, TaskOptions
from app.schemas.models import ImageGenerationRequest, ImageProcessingRequest
from app.services.image_templates import DIMENSION_TEMPLATES, IMAGE_SCENE_STYLES
from app.services.model_gateway import model_gateway


class ImageGenerationService:
    def generate_outputs(self, task_id: str, task_input: TaskInput, task_options: TaskOptions) -> list[GeneratedOutput]:
        outputs: list[GeneratedOutput] = []
        category = task_input.category or "general"
        language = task_input.language or "zh-CN"
        scene_count = max(1, min(task_options.image_scene_count, 8))

        scene_prompt = self._build_scene_prompt(task_input, task_options)
        scene_result = model_gateway.generate_images(
            ImageGenerationRequest(
                prompt=scene_prompt,
                count=scene_count,
                reference_asset_ids=task_input.source_image_ids,
                metadata={"category": category, "ratio": task_options.output_ratio},
            )
        )
        for index, image in enumerate(scene_result.images, start=1):
            style_key = list(IMAGE_SCENE_STYLES.keys())[(index - 1) % len(IMAGE_SCENE_STYLES)]
            style_label = IMAGE_SCENE_STYLES[style_key]
            outputs.append(
                GeneratedOutput(
                    id=f"{task_id}_scene_{index}",
                    task_id=task_id,
                    output_type=OutputType.IMAGE,
                    label=f"场景图 {index} · {style_label}",
                    content_url=image.url,
                )
            )

        if task_options.generate_clean_image:
            clean_result = model_gateway.process_image(
                ImageProcessingRequest(
                    asset_id=task_input.source_image_ids[0] if task_input.source_image_ids else None,
                    operation="clean",
                    metadata={"category": category},
                )
            )
            outputs.append(
                GeneratedOutput(
                    id=f"{task_id}_clean",
                    task_id=task_id,
                    output_type=OutputType.IMAGE,
                    label="纯净图",
                    content_url=clean_result.output_url,
                )
            )

        if task_options.generate_dimension_image:
            template_name = DIMENSION_TEMPLATES.get(language, DIMENSION_TEMPLATES["zh-CN"])
            dimension_result = model_gateway.process_image(
                ImageProcessingRequest(
                    asset_id=task_input.source_image_ids[0] if task_input.source_image_ids else None,
                    operation="dimension",
                    metadata={"category": category, "language": language, "dimensions": task_input.dimensions},
                )
            )
            outputs.append(
                GeneratedOutput(
                    id=f"{task_id}_dimension",
                    task_id=task_id,
                    output_type=OutputType.IMAGE,
                    label=f"尺寸图 · {template_name}",
                    content_url=dimension_result.output_url,
                )
            )

        return outputs

    def build_node_payload(self, node_code: str, task_input: TaskInput, task_options: TaskOptions) -> dict:
        category = task_input.category or "general"
        language = task_input.language or "zh-CN"
        if node_code == "generate_scene_images":
            return {
                "message": f"generated {task_options.image_scene_count} scene images",
                "scene_count": task_options.image_scene_count,
                "category": category,
                "ratio": task_options.output_ratio,
                "provider": task_options.mode,
            }
        if node_code == "generate_clean_image":
            return {
                "message": "generated clean product image",
                "background": "transparent_or_white",
                "category": category,
                "source_asset_id": task_input.source_image_ids[0] if task_input.source_image_ids else None,
            }
        if node_code == "generate_dimension_image":
            return {
                "message": "generated dimension image",
                "language": language,
                "dimensions": task_input.dimensions,
                "source_asset_id": task_input.source_image_ids[0] if task_input.source_image_ids else None,
            }
        return {}

    def _build_scene_prompt(self, task_input: TaskInput, task_options: TaskOptions) -> str:
        subject = task_input.title_hint or task_input.description or "商品"
        category = task_input.category or "通用类目"
        return (
            f"为电商商品生成场景图：{subject}。"
            f"类目：{category}。"
            f"输出比例：{task_options.output_ratio}。"
            "要求主体清晰、适合商品上架和详情展示。"
        )


image_generation_service = ImageGenerationService()
