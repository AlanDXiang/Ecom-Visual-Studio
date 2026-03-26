import Link from "next/link";

import { formatStatus, formatTaskTitle, getTasks, type TaskRecord, type TaskStatus } from "../../lib/api";

type TasksPageProps = {
  searchParams: Promise<{
    status?: string;
    category?: string;
  }>;
};

const STATUS_OPTIONS: Array<{ value: "all" | TaskStatus; label: string }> = [
  { value: "all", label: "全部状态" },
  { value: "queued", label: "排队中" },
  { value: "running", label: "执行中" },
  { value: "succeeded", label: "已完成" },
  { value: "failed", label: "失败" },
  { value: "cancelled", label: "已取消" },
];

function filterTasks(tasks: TaskRecord[], status: string, category: string): TaskRecord[] {
  return tasks.filter((task) => {
    const matchesStatus = status === "all" || task.status === status;
    const matchesCategory = !category || (task.input.category || "").toLowerCase().includes(category.toLowerCase());
    return matchesStatus && matchesCategory;
  });
}

export default async function TasksPage({ searchParams }: TasksPageProps) {
  const params = await searchParams;
  const status = params.status || "all";
  const category = params.category || "";
  const tasks = await getTasks();
  const filteredTasks = filterTasks(tasks, status, category);

  return (
    <div className="grid" style={{ gap: 24 }}>
      <section className="hero">
        <span className="status">历史记录</span>
        <h1>任务历史与结果回看</h1>
        <p>这里展示当前所有任务，并支持按任务状态和类目关键字筛选。</p>
      </section>

      <section className="card">
        <strong>筛选条件</strong>
        <form className="filter-row" action="/tasks" method="get">
          <label className="field compact">
            <span>状态</span>
            <select name="status" defaultValue={status}>
              {STATUS_OPTIONS.map((option) => (
                <option key={option.value} value={option.value}>
                  {option.label}
                </option>
              ))}
            </select>
          </label>
          <label className="field compact">
            <span>类目关键词</span>
            <input name="category" type="text" defaultValue={category} placeholder="例如 bath / pet / storage" />
          </label>
          <div className="button-row align-end">
            <button className="button" type="submit">
              应用筛选
            </button>
            <Link className="button secondary" href="/tasks">
              重置
            </Link>
          </div>
        </form>
      </section>

      <section className="card">
        <strong>任务列表</strong>
        {filteredTasks.length > 0 ? (
          <ul className="panel-list">
            {filteredTasks.map((task) => (
              <li key={task.id}>
                <Link href={`/tasks/${task.id}`}>
                  <strong style={{ marginBottom: 8 }}>{formatTaskTitle(task)}</strong>
                  <div className="muted">状态：{formatStatus(task.status)}</div>
                  <div className="muted">类目：{task.input.category || "未填写"}</div>
                  <div className="muted code-block">{task.id}</div>
                </Link>
              </li>
            ))}
          </ul>
        ) : (
          <p className="muted">当前筛选条件下没有任务。你可以先创建一个新任务试试。</p>
        )}
      </section>
    </div>
  );
}
