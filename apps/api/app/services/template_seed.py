DEFAULT_TEMPLATES: list[dict] = [
    {
        "id": "b42eb2ba-f4ce-4f4d-a744-2976cc8e6245",
        "template_type": "text",
        "category": "bath_mat",
        "title": "地垫文案模板",
        "summary": "适合浴室地垫、门垫等家居类目，偏转化风格。",
        "content": {
            "title_pattern": "平台化标题 + 材质 + 使用场景",
            "bullets": ["吸水快干", "防滑底部", "易清洁"],
        },
        "enabled": True,
    },
    {
        "id": "ee5fe5a3-89c0-4fb5-8508-43f4735755f2",
        "template_type": "image",
        "category": "pet",
        "title": "宠物用品场景模板",
        "summary": "适合宠物水碗、宠物窝、宠物玩具的轻生活场景图。",
        "content": {
            "styles": ["lifestyle", "studio", "detail"],
            "ratio": "1:1",
        },
        "enabled": True,
    },
    {
        "id": "8e6e991d-4768-45a3-82bf-c779b8d36989",
        "template_type": "video",
        "category": "storage",
        "title": "收纳用品视频模板",
        "summary": "适合收纳盒、整理箱等 5 秒展示视频模板。",
        "content": {
            "duration_seconds": 5,
            "shots": ["开场展示", "细节切换", "收尾定格"],
        },
        "enabled": True,
    },
    {
        "id": "4b6e0086-2fc8-4c32-a698-d7e4e84c6a54",
        "template_type": "image",
        "category": "tablecloth",
        "title": "桌布尺寸图模板",
        "summary": "适合桌布、桌垫、桌旗等中英双语尺寸标注。",
        "content": {
            "dimension_style": "bilingual",
            "units": ["cm", "inch"],
        },
        "enabled": True,
    },
]
