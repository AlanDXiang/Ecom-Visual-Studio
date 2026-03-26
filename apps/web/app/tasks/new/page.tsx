"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { startTransition, useState } from "react";

const defaultDescription = "浴室防滑地垫，吸水快干，适合浴室门口";

type CreateTaskResponse = {
  task?: {
    id: string;
  };
  detail?: string;
};

type UploadAssetResponse = {
  asset?: {
    id: string;
  };
  detail?: string;
};

export default function NewTaskPage() {
  const router = useRouter();
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [includeText, setIncludeText] = useState(true);
  const [includeImages, setIncludeImages] = useState(true);
  const [includeCleanImage, setIncludeCleanImage] = useState(true);
  const [includeDimensionImage, setIncludeDimensionImage] = useState(true);
  const [includeVideo, setIncludeVideo] = useState(false);

  async function handleSubmit(formData: FormData) {
    setIsSubmitting(true);
    setError(null);

    const description = String(formData.get("description") || defaultDescription).trim();
    const category = String(formData.get("category") || "bath_mat");
    const platform = String(formData.get("platform") || "amazon");
    const language = String(formData.get("language") || "zh-CN");
    const audience = String(formData.get("target_audience") || "").trim();
    const sellingPoints = String(formData.get("selling_points") || "")
      .split(/\r?\n|,|，/)
      .map((item) => item.trim())
      .filter(Boolean);
    const dimensionsRaw = String(formData.get("dimensions") || "").trim();
    const mode = String(formData.get("mode") || "quick");
    const imageSceneCount = Number(formData.get("image_scene_count") || 6);
    const outputRatio = String(formData.get("output_ratio") || "1:1");
    const selectedFile = formData.get("reference_image");

    let sourceImageIds: string[] = [];
    if (selectedFile instanceof File && selectedFile.size > 0) {
      const uploadFormData = new FormData();
      uploadFormData.append("file", selectedFile);
      const uploadResponse = await fetch("/api/assets/upload", {
        method: "POST",
        body: uploadFormData,
      });
      const uploadData = (await uploadResponse.json().catch(() => ({}))) as UploadAssetResponse;
      if (!uploadResponse.ok || !uploadData.asset?.id) {
        setError(uploadData.detail || "参考图上传失败，请确认后端服务已启动。");
        setIsSubmitting(false);
        return;
      }
      sourceImageIds = [uploadData.asset.id];
    }

    const payload = {
      task_type: "bundle_generate",
      input: {
        title_hint: description,
        description,
        category,
        platform,
        language,
        target_audience: audience || null,
        selling_points: sellingPoints,
        source_image_ids: sourceImageIds,
        dimensions: dimensionsRaw ? { raw: dimensionsRaw } : {},
      },
      options: {
        generate_text: includeText,
        generate_images: includeImages,
        generate_clean_image: includeCleanImage,
        generate_dimension_image: includeDimensionImage,
        generate_video: includeVideo,
        image_scene_count: imageSceneCount,
        output_ratio: outputRatio,
        mode,
      },
    };

    try {
      const response = await fetch("/api/tasks", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Accept: "application/json",
        },
        body: JSON.stringify(payload),
      });
      const data = (await response.json().catch(() => ({}))) as CreateTaskResponse;

      if (!response.ok || !data.task?.id) {
        setError(data.detail || "任务创建失败，请确认后端服务已启动。");
        setIsSubmitting(false);
        return;
      }

      startTransition(() => {
        router.push(`/tasks/${data.task!.id}`);
      });
    } catch {
      setError("任务创建失败，请确认 Next.js 与 FastAPI 都已启动。");
      setIsSubmitting(false);
    }
  }

  return (
    <form
      className="grid columns-2"
      action={async (formData) => {
        await handleSubmit(formData);
      }}
    >
      <section className="card">
        <strong className="section-title">新建商品生成任务</strong>
        <p className="muted">当前已接入真实创建任务接口。若选择参考图，会先上传文件并拿到 `asset_id`。</p>
        <div className="form-grid">
          <label className="field">
            <span>商品名称 / 一句话描述</span>
            <textarea name="description" rows={4} defaultValue={defaultDescription} />
          </label>
          <label className="field">
            <span>商品类目</span>
            <select name="category" defaultValue="bath_mat">
              <option value="bath_mat">地垫</option>
              <option value="pet">宠物用品</option>
              <option value="storage">收纳用品</option>
            </select>
          </label>
          <label className="field">
            <span>目标平台</span>
            <select name="platform" defaultValue="amazon">
              <option value="amazon">Amazon</option>
              <option value="shopify">Shopify</option>
              <option value="tiktok">TikTok Shop</option>
              <option value="temu">Temu</option>
            </select>
          </label>
          <label className="field">
            <span>输出语言</span>
            <select name="language" defaultValue="zh-CN">
              <option value="zh-CN">中文</option>
              <option value="en-US">英文</option>
            </select>
          </label>
          <label className="field">
            <span>目标受众</span>
            <input name="target_audience" type="text" placeholder="例如：租房青年 / 宠物家庭" />
          </label>
          <label className="field">
            <span>卖点关键词</span>
            <textarea name="selling_points" rows={3} placeholder="支持换行、英文逗号、中文逗号分隔" defaultValue="吸水快干, 防滑底部, 易清洁" />
          </label>
          <label className="field">
            <span>参考图上传</span>
            <input name="reference_image" type="file" accept="image/*" />
            <span className="muted">当前支持单图上传，后端会先保存本地文件并创建资产记录。</span>
          </label>
        </div>
      </section>

      <section className="card">
        <strong className="section-title">输出配置</strong>
        <div className="check-grid" style={{ marginBottom: 16 }}>
          <label className="toggle">
            <input type="checkbox" checked={includeText} onChange={(e) => setIncludeText(e.target.checked)} />
            <span>文本内容</span>
          </label>
          <label className="toggle">
            <input type="checkbox" checked={includeImages} onChange={(e) => setIncludeImages(e.target.checked)} />
            <span>商品场景图</span>
          </label>
          <label className="toggle">
            <input type="checkbox" checked={includeCleanImage} onChange={(e) => setIncludeCleanImage(e.target.checked)} />
            <span>白底纯净图</span>
          </label>
          <label className="toggle">
            <input type="checkbox" checked={includeDimensionImage} onChange={(e) => setIncludeDimensionImage(e.target.checked)} />
            <span>尺寸图</span>
          </label>
          <label className="toggle">
            <input type="checkbox" checked={includeVideo} onChange={(e) => setIncludeVideo(e.target.checked)} />
            <span>5 秒展示视频</span>
          </label>
        </div>
        <div className="form-grid">
          <label className="field">
            <span>生成模式</span>
            <select name="mode" defaultValue="quick">
              <option value="quick">快速模式</option>
              <option value="pro">专业模式</option>
            </select>
          </label>
          <label className="field">
            <span>场景图数量</span>
            <select name="image_scene_count" defaultValue="6">
              <option value="4">4 张</option>
              <option value="6">6 张</option>
              <option value="8">8 张</option>
            </select>
          </label>
          <label className="field">
            <span>输出比例</span>
            <select name="output_ratio" defaultValue="1:1">
              <option value="1:1">1:1</option>
              <option value="4:5">4:5</option>
              <option value="16:9">16:9</option>
            </select>
          </label>
          <label className="field">
            <span>尺寸信息</span>
            <input name="dimensions" type="text" defaultValue="50cm x 80cm" />
          </label>
        </div>
        {error ? <p className="error-text">{error}</p> : null}
        <div className="button-row" style={{ marginTop: 20 }}>
          <button className="button" type="submit" disabled={isSubmitting}>
            {isSubmitting ? "提交中..." : "提交任务"}
          </button>
          <Link className="button secondary" href="/">
            返回工作台
          </Link>
        </div>
      </section>
    </form>
  );
}
