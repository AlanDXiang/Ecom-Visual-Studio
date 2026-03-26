import json

from app.domain.models import GeneratedOutput, OutputType, TaskInput
from app.schemas.models import TextGenerationRequest
from app.services.model_gateway import model_gateway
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

        system_prompt = (
            "你是电商商品内容生成助手。"
            "请输出 JSON，包含 title、bullets、description 三个字段。"
            "bullets 必须是字符串数组。"
        )
        user_prompt = (
            f"平台：{platform}\n"
            f"语言：{language}\n"
            f"类目：{category}\n"
            f"商品：{subject}\n"
            f"风格前缀：{guide['title_prefix']}\n"
            f"卖点提示：{', '.join(selling_points)}\n"
            "请生成适合商品上架的标题、卖点和长描述。"
        )
        request = TextGenerationRequest(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            metadata={
                "subject": subject,
                "category": category,
                "platform": platform,
                "language": language,
            },
        )
        result = model_gateway.generate_text(request)
        structured = self._parse_content(result.content, subject, category, guide, selling_points)

        bullets = "\n".join(
            f"{index + 1}. {guide['bullet_prefix']}：{point}"
            for index, point in enumerate(structured["bullets"][:5])
        )
        source_suffix = "（fallback）" if result.used_fallback else f"（{result.provider}）"

        return [
            GeneratedOutput(
                id=f"{task_id}_text_title",
                task_id=task_id,
                output_type=OutputType.TEXT,
                label=f"标题{source_suffix}",
                content_text=structured["title"],
            ),
            GeneratedOutput(
                id=f"{task_id}_text_bullets",
                task_id=task_id,
                output_type=OutputType.TEXT,
                label=f"卖点{source_suffix}",
                content_text=bullets,
            ),
            GeneratedOutput(
                id=f"{task_id}_text_description",
                task_id=task_id,
                output_type=OutputType.TEXT,
                label=f"长描述{source_suffix}",
                content_text=structured["description"],
            ),
        ]

    def _parse_content(
        self,
        content: str,
        subject: str,
        category: str,
        guide: dict,
        selling_points: list[str],
    ) -> dict:
        try:
            parsed = json.loads(content)
            bullets = parsed.get("bullets") or selling_points
            if not isinstance(bullets, list):
                bullets = selling_points
            return {
                "title": parsed.get("title") or f"{guide['title_prefix']} {subject} | {category}",
                "bullets": [str(item) for item in bullets],
                "description": parsed.get("description") or f"{guide['description_prefix']}：围绕 {subject} 的用途、材质、适用人群与购买理由展开。",
            }
        except json.JSONDecodeError:
            return {
                "title": f"{guide['title_prefix']} {subject} | {category}",
                "bullets": selling_points,
                "description": f"{guide['description_prefix']}：围绕 {subject} 的用途、材质、适用人群与购买理由展开。",
            }


text_generation_service = TextGenerationService()
