import Link from "next/link";

import { listTemplates } from "../../lib/api";

type TemplatesPageProps = {
  searchParams: Promise<{
    category?: string;
  }>;
};

export default async function TemplatesPage({ searchParams }: TemplatesPageProps) {
  const params = await searchParams;
  const category = params.category || "";
  const templates = await listTemplates(category || undefined);

  return (
    <div className="grid" style={{ gap: 24 }}>
      <section className="hero">
        <span className="status">模板中心</span>
        <h1>类目模板与提示词预设</h1>
        <p>这里展示当前内置模板，支持按类目筛选，后续可替换为数据库动态模板。</p>
      </section>

      <section className="card">
        <strong>筛选条件</strong>
        <form className="filter-row" action="/templates" method="get">
          <label className="field compact">
            <span>类目</span>
            <input name="category" type="text" defaultValue={category} placeholder="例如 bath_mat / pet / storage" />
          </label>
          <div className="button-row align-end">
            <button className="button" type="submit">
              应用筛选
            </button>
            <Link className="button secondary" href="/templates">
              重置
            </Link>
          </div>
        </form>
      </section>

      <section className="card">
        <strong>模板列表</strong>
        {templates.length > 0 ? (
          <ul className="panel-list">
            {templates.map((template) => (
              <li key={template.id}>
                <strong style={{ marginBottom: 8 }}>{template.title}</strong>
                <div className="muted">类型：{template.template_type}</div>
                <div className="muted">类目：{template.category}</div>
                <div className="muted">{template.summary}</div>
                <div className="muted code-block">{JSON.stringify(template.content)}</div>
              </li>
            ))}
          </ul>
        ) : (
          <p className="muted">当前筛选条件下没有模板。</p>
        )}
      </section>
    </div>
  );
}
