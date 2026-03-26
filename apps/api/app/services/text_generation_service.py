from app.domain.models import GeneratedOutput, OutputType, TaskInput
from app.services.prompt_templates import TEXT_STYLE_GUIDES


class TextGenerationService:
    def generate_outputs(self, task_id: str, task_input: TaskInput) -> list[GeneratedOutput]:
        platform = task_input.platform or "amazon"
        language = task_input.language or "zh-CN"
        style = TEXT_STYLE_GUIDES.get(platform, TEXT_STYLE_GUIDES["amazon"])
        guide = style.get(language, style.get("zh-CN"))

        subject = task_input.title_hint or task_input.description or "商品"
        category = task_input.category or "通用类目"
        selling_points = task_input.selling_points or [
            "突出核心材质",
            "强调使用场景",
            "突出平台转化点",
        ]

        bullets = "\n".join(
            f"{index + 1}. {guide['bullet_prefix']}：{point}"
            for index, point in enumerate(selling_points[:5])
        )

        return [
            GeneratedOutput(
                id=f"{task_id}_text_title",
                task_id=task_id,
                output_type=OutputType.TEXT,
                label="标题",
                content_text=f"{guide['title_prefix']} {subject} | {category}",
            ),
            GeneratedOutput(
                id=f"{task_id}_text_bullets",
                task_id=task_id,
                output_type=OutputType.TEXT,
                label="卖点",
                content_text=bullets,
            ),
            GeneratedOutput(
                id=f"{task_id}_text_description",
                task_id=task_id,
                output_type=OutputType.TEXT,
                label="长描述",
                content_text=f"{guide['description_prefix']}：围绕 {subject} 的用途、材质、适用人群与购买理由展开。",
            ),
        ]


text_generation_service = TextGenerationService()
