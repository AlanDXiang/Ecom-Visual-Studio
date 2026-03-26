BUNDLE_WORKFLOW_TEMPLATE = {
    "code": "bundle_generate_v1",
    "name": "Bundle Generate V1",
    "version": 1,
    "nodes": [
        {"node_code": "validate_input", "node_type": "validate"},
        {"node_code": "generate_listing_text", "node_type": "model_call"},
        {"node_code": "generate_scene_images", "node_type": "model_call"},
        {"node_code": "generate_clean_image", "node_type": "media_process"},
        {"node_code": "generate_dimension_image", "node_type": "media_process"},
        {"node_code": "generate_showcase_video", "node_type": "model_call"},
        {"node_code": "aggregate_outputs", "node_type": "aggregate"},
    ],
}


TEXT_WORKFLOW_TEMPLATE = {
    "code": "text_generate_v1",
    "name": "Text Generate V1",
    "version": 1,
    "nodes": [
        {"node_code": "validate_input", "node_type": "validate"},
        {"node_code": "generate_listing_text", "node_type": "model_call"},
        {"node_code": "aggregate_outputs", "node_type": "aggregate"},
    ],
}


IMAGE_WORKFLOW_TEMPLATE = {
    "code": "image_generate_v1",
    "name": "Image Generate V1",
    "version": 1,
    "nodes": [
        {"node_code": "validate_input", "node_type": "validate"},
        {"node_code": "generate_scene_images", "node_type": "model_call"},
        {"node_code": "generate_clean_image", "node_type": "media_process"},
        {"node_code": "generate_dimension_image", "node_type": "media_process"},
        {"node_code": "aggregate_outputs", "node_type": "aggregate"},
    ],
}


VIDEO_WORKFLOW_TEMPLATE = {
    "code": "video_generate_v1",
    "name": "Video Generate V1",
    "version": 1,
    "nodes": [
        {"node_code": "validate_input", "node_type": "validate"},
        {"node_code": "generate_showcase_video", "node_type": "model_call"},
        {"node_code": "aggregate_outputs", "node_type": "aggregate"},
    ],
}
