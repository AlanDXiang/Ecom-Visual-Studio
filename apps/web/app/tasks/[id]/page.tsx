type TaskDetailPageProps = {
  params: Promise<{ id: string }>;
};

const textOutputs = ["Amazon 标题草稿", "5 条 Bullet Points", "中文长描述", "SEO 关键词建议"];
const imageOutputs = ["场景图 01", "场景图 02", "白底图", "尺寸标注图"];

export default async function TaskDetailPage({ params }: TaskDetailPageProps) {
  const { id } = await params;

  return (
    <div className="grid" style={{ gap: 24 }}>
      <section className="hero">
        <span className="status">任务 {id}</span>
        <h1>浴室防滑地垫整包生成</h1>
        <p>任务详情页会成为后续最核心的使用页面，集中承载输入回显、结果预览、重生成与下载。</p>
      </section>

      <section className="grid columns-2">
        <div className="card">
          <strong>输入参数回显</strong>
          <ul className="panel-list">
            <li>类目：地垫</li>
            <li>平台：Amazon</li>
            <li>语言：中文 / 英文</li>
            <li>输出：文本、场景图、白底图、尺寸图、视频</li>
          </ul>
        </div>
        <div className="card">
          <strong>任务状态</strong>
          <ul className="panel-list">
            <li>状态：运行中</li>
            <li>文本节点：已完成</li>
            <li>图片节点：生成中</li>
            <li>视频节点：排队中</li>
          </ul>
        </div>
      </section>

      <section className="grid columns-2">
        <div className="card">
          <strong>文本结果</strong>
          <ul className="panel-list">
            {textOutputs.map((item) => (
              <li key={item}>{item}</li>
            ))}
          </ul>
        </div>
        <div className="card">
          <strong>图片结果</strong>
          <ul className="panel-list">
            {imageOutputs.map((item) => (
              <li key={item}>{item}</li>
            ))}
          </ul>
        </div>
      </section>

      <section className="card">
        <strong>操作区</strong>
        <div className="button-row">
          <a className="button" href="#">
            下载全部结果
          </a>
          <a className="button secondary" href="#">
            重新生成标题
          </a>
          <a className="button secondary" href="#">
            重新生成单张场景图
          </a>
        </div>
      </section>
    </div>
  );
}
