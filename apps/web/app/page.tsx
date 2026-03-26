import Link from "next/link";

import { formatStatus, formatTaskTitle, getTasks } from "../lib/api";

export default async function DashboardPage() {
  const tasks = await getTasks();
  const recentTasks = tasks.slice(0, 6);

  return (
    <div className="grid" style={{ gap: 24 }}>
      <section className="hero">
        <span className="status">API Connected Dashboard</span>
        <h1>一句话或一张图，生成商品文案、场景图、纯净图和短视频。</h1>
        <p>工作台已经接到现有任务接口。后端服务启动后，这里会实时显示任务列表和状态。</p>
        <div className="button-row">
          <Link href="/tasks/new" className="button">
            开始生成
          </Link>
          <Link href="/tasks" className="button secondary">
            查看历史
          </Link>
          {recentTasks[0] ? (
            <Link href={`/tasks/${recentTasks[0].id}`} className="button secondary">
              查看最新任务
            </Link>
          ) : null}
        </div>
      </section>

      <section className="grid columns-2">
        <div className="card">
          <strong>快速开始模板</strong>
          <div className="tag-row">
            <span className="tag">地垫场景图</span>
            <span className="tag">宠物用品标题</span>
            <span className="tag">桌布尺寸图</span>
            <span className="tag">5 秒展示视频</span>
          </div>
        </div>
        <div className="card">
          <strong>本期已接入 API</strong>
          <ul className="panel-list">
            <li>任务列表</li>
            <li>任务详情</li>
            <li>任务结果输出</li>
            <li>工作流状态与日志</li>
          </ul>
        </div>
      </section>

      <section className="card">
        <strong>最近任务</strong>
        {recentTasks.length > 0 ? (
          <ul className="panel-list">
            {recentTasks.map((task) => (
              <li key={task.id}>
                <Link href={`/tasks/${task.id}`}>
                  {formatTaskTitle(task)} · <span className="muted">{formatStatus(task.status)}</span>
                </Link>
              </li>
            ))}
          </ul>
        ) : (
          <p className="muted">还没有从 API 读到任务。请先启动 FastAPI，并创建至少一个任务。</p>
        )}
      </section>
    </div>
  );
}
