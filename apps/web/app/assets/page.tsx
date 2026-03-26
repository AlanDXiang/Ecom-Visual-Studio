import Link from "next/link";

import { listAssets } from "../../lib/api";

type AssetsPageProps = {
  searchParams: Promise<{
    asset_type?: string;
  }>;
};

const ASSET_TYPES = [
  { value: "", label: "全部资产" },
  { value: "original_image", label: "原始图片" },
  { value: "generated_image", label: "生成图片" },
  { value: "video", label: "视频" },
];

export default async function AssetsPage({ searchParams }: AssetsPageProps) {
  const params = await searchParams;
  const assetType = params.asset_type || "";
  const assets = await listAssets(assetType || undefined);

  return (
    <div className="grid" style={{ gap: 24 }}>
      <section className="hero">
        <span className="status">资产库</span>
        <h1>上传素材与生成素材归档</h1>
        <p>这里展示当前可用资产，支持按类型筛选和直接下载。</p>
      </section>

      <section className="card">
        <strong>筛选条件</strong>
        <form className="filter-row" action="/assets" method="get">
          <label className="field compact">
            <span>资产类型</span>
            <select name="asset_type" defaultValue={assetType}>
              {ASSET_TYPES.map((option) => (
                <option key={option.label} value={option.value}>
                  {option.label}
                </option>
              ))}
            </select>
          </label>
          <div className="button-row align-end">
            <button className="button" type="submit">
              应用筛选
            </button>
            <Link className="button secondary" href="/assets">
              重置
            </Link>
          </div>
        </form>
      </section>

      <section className="card">
        <strong>资产列表</strong>
        {assets.length > 0 ? (
          <ul className="panel-list">
            {assets.map((asset) => (
              <li key={asset.id}>
                <strong style={{ marginBottom: 8 }}>{asset.file_name}</strong>
                <div className="muted">类型：{asset.asset_type}</div>
                <div className="muted">大小：{asset.file_size ?? 0} bytes</div>
                <div className="button-row" style={{ marginTop: 8 }}>
                  <a className="button secondary" href={`/api/assets/${asset.id}/download`}>
                    下载
                  </a>
                  <span className="muted code-block">{asset.id}</span>
                </div>
              </li>
            ))}
          </ul>
        ) : (
          <p className="muted">当前没有可展示资产。你可以先去新建任务页上传一张参考图。</p>
        )}
      </section>
    </div>
  );
}
