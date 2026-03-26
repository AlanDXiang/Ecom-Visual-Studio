import Link from "next/link";

const recentTasks = [
  { id: "task_0001", name: "浴室地垫整包生成", status: "生成中" },
  { id: "task_0002", name: "宠物折叠水碗图片优化", status: "已完成" },
  { id: "task_0003", name: "桌布英文文案重写", status: "已完成" },
];

export default function DashboardPage() {
  return (
    <div className="grid" style={{ gap: 24 }}>
      <section className="hero">
        <span className="status">MVP P0 Skeleton</span>
        <h1>一句话或一张图，生成商品文案、场景图、纯净图和短视频。</h1>
        <p>
          这一版先搭好任务创建、模型抽象、结果页与历史任务入口，为后续接入真实生成链路做准备。
        </p>
        <div className="button-row">
          <Link href="/tasks/new" className="button">
            开始生成
          </Link>
          <Link href="/tasks/task_0001" className="button secondary">
            查看任务详情
          </Link>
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
          <strong>本期 P0 范围</strong>
          <ul className="panel-list">
            <li>任务创建与任务状态流</li>
            <li>文本 / 图片 / 视频输出选项</li>
            <li>模型配置抽象层</li>
            <li>任务详情与结果分组视图</li>
          </ul>
        </div>
      </section>

      <section className="card">
        <strong>最近任务</strong>
        <ul className="panel-list">
          {recentTasks.map((task) => (
            <li key={task.id}>
              <Link href={`/tasks/${task.id}`}>
                {task.name} · <span className="muted">{task.status}</span>
              </Link>
            </li>
          ))}
        </ul>
      </section>
    </div>
  );
}

