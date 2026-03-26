import Link from "next/link";

import { formatStatus, getAssets, getTask, getTaskLogs, getTaskOutputs, getTaskWorkflow } from "../../../lib/api";

type TaskDetailPageProps = {
  params: Promise<{ id: string }>;
};

export default async function TaskDetailPage({ params }: TaskDetailPageProps) {
  const { id } = await params;
  const [task, outputs, workflow, logs] = await Promise.all([
    getTask(id),
    getTaskOutputs(id),
    getTaskWorkflow(id),
    getTaskLogs(id),
  ]);

  if (!task) {
    return (
      <div className="grid" style={{ gap: 24 }}>
        <section className="hero">
          <span className="status">任务未找到</span>
          <h1>{id}</h1>
          <p>当前没有从 API 获取到该任务。请确认后端已启动，并且任务 ID 存在。</p>
          <div className="button-row">
            <Link href="/" className="button secondary">
              返回工作台
            </Link>
          </div>
        </section>
      </div>
    );
  }

  const assets = await getAssets(task.input.source_image_ids);
  const textOutputs = outputs.filter((output) => output.output_type === "text");
  const imageOutputs = outputs.filter((output) => output.output_type === "image");
  const videoOutputs = outputs.filter((output) => output.output_type === "video");

  return (
    <div className="grid" style={{ gap: 24 }}>
      <section className="hero">
        <span className="status">{formatStatus(task.status)}</span>
        <h1>{task.input.title_hint || task.input.description || task.id}</h1>
        <p>任务详情页已接到任务详情、输出结果、工作流状态、执行日志和参考资产接口。</p>
      </section>

      <section className="grid columns-2">
        <div className="card">
          <strong>输入参数回显</strong>
          <ul className="panel-list">
            <li>类目：{task.input.category || "未填写"}</li>
            <li>平台：{task.input.platform || "未填写"}</li>
            <li>语言：{task.input.language || "未填写"}</li>
            <li>模式：{task.options.mode}</li>
            <li>比例：{task.options.output_ratio}</li>
          </ul>
        </div>
        <div className="card">
          <strong>任务状态</strong>
          {workflow ? (
            <ul className="panel-list">
              <li>工作流状态：{formatStatus(workflow.status)}</li>
              {workflow.nodes.map((node) => (
                <li key={node.id}>
                  {node.node_code} · <span className="muted">{node.status}</span>
                </li>
              ))}
            </ul>
          ) : (
            <p className="muted">还没有读到工作流实例。</p>
          )}
        </div>
      </section>

      <section className="card">
        <strong>参考资产</strong>
        {assets.length > 0 ? (
          <ul className="panel-list">
            {assets.map((asset) => (
              <li key={asset.id}>
                {asset.file_name}
                <div className="button-row" style={{ marginTop: 8 }}>
                  <a className="button secondary" href={`/api/assets/${asset.id}/download`}>
                    下载原图
                  </a>
                  <span className="muted code-block">{asset.id}</span>
                </div>
              </li>
            ))}
          </ul>
        ) : (
          <p className="muted">当前任务没有关联参考资产。</p>
        )}
      </section>

      <section className="grid columns-2">
        <div className="card">
          <strong>文本结果</strong>
          {textOutputs.length > 0 ? (
            <ul className="panel-list">
              {textOutputs.map((item) => (
                <li key={item.id}>
                  <strong style={{ marginBottom: 8 }}>{item.label}</strong>
                  <div className="muted">{item.content_text}</div>
                </li>
              ))}
            </ul>
          ) : (
            <p className="muted">暂无文本结果。</p>
          )}
        </div>
        <div className="card">
          <strong>图片结果</strong>
          {imageOutputs.length > 0 ? (
            <ul className="panel-list">
              {imageOutputs.map((item) => (
                <li key={item.id}>
                  {item.label}
                  <div className="muted code-block">{item.content_url}</div>
                </li>
              ))}
            </ul>
          ) : (
            <p className="muted">暂无图片结果。</p>
          )}
        </div>
      </section>

      <section className="grid columns-2">
        <div className="card">
          <strong>视频结果</strong>
          {videoOutputs.length > 0 ? (
            <ul className="panel-list">
              {videoOutputs.map((item) => (
                <li key={item.id}>
                  {item.label}
                  <div className="muted code-block">{item.content_url}</div>
                </li>
              ))}
            </ul>
          ) : (
            <p className="muted">暂无视频结果。</p>
          )}
        </div>
        <div className="card">
          <strong>执行日志</strong>
          {logs.length > 0 ? (
            <ul className="panel-list">
              {logs.map((log) => (
                <li key={`${log.node_code}-${log.started_at ?? "pending"}`}>
                  {log.node_code} · {log.message}
                  <div className="muted">{log.status}</div>
                </li>
              ))}
            </ul>
          ) : (
            <p className="muted">暂无执行日志。</p>
          )}
        </div>
      </section>

      <section className="card">
        <strong>操作区</strong>
        <div className="button-row">
          <Link className="button secondary" href="/">
            返回工作台
          </Link>
          <Link className="button secondary" href="/tasks/new">
            新建任务
          </Link>
        </div>
      </section>
    </div>
  );
}
