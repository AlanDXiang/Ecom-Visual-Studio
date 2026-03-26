from app.domain.models import GeneratedOutput, OutputType, TaskInput, TaskOptions
from app.services.image_templates import DIMENSION_TEMPLATES, IMAGE_SCENE_STYLES


class ImageGenerationService:
    def generate_outputs(self, task_id: str, task_input: TaskInput, task_options: TaskOptions) -> list[GeneratedOutput]:
        outputs: list[GeneratedOutput] = []
        category = task_input.category or "general"
        language = task_input.language or "zh-CN"
        scene_count = max(1, min(task_options.image_scene_count, 8))

        for index in range(scene_count):
            style_key = list(IMAGE_SCENE_STYLES.keys())[index % len(IMAGE_SCENE_STYLES)]
            style_label = IMAGE_SCENE_STYLES[style_key]
            outputs.append(
                GeneratedOutput(
                    id=f"{task_id}_scene_{index + 1}",
                    task_id=task_id,
                    output_type=OutputType.IMAGE,
                    label=f"场景图 {index + 1} · {style_label}",
                    content_url=f"/placeholder/{category}/scene-{index + 1}.png",
                )
            )

        if task_options.generate_clean_image:
            outputs.append(
                GeneratedOutput(
                    id=f"{task_id}_clean",
                    task_id=task_id,
                    output_type=OutputType.IMAGE,
                    label="纯净图",
                    content_url=f"/placeholder/{category}/clean.png",
                )
            )

        if task_options.generate_dimension_image:
            template_name = DIMENSION_TEMPLATES.get(language, DIMENSION_TEMPLATES["zh-CN"])
            outputs.append(
                GeneratedOutput(
                    id=f"{task_id}_dimension",
                    task_id=task_id,
                    output_type=OutputType.IMAGE,
                    label=f"尺寸图 · {template_name}",
                    content_url=f"/placeholder/{category}/dimension.png",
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
            }
        if node_code == "generate_clean_image":
            return {
                "message": "generated clean product image",
                "background": "transparent_or_white",
                "category": category,
            }
        if node_code == "generate_dimension_image":
            return {
                "message": "generated dimension image",
                "language": language,
                "dimensions": task_input.dimensions,
            }
        return {}


image_generation_service = ImageGenerationService()
