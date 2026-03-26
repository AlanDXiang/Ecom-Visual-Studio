export default function NewTaskPage() {
  return (
    <div className="grid columns-2">
      <section className="card">
        <strong className="section-title">新建商品生成任务</strong>
        <p className="muted">对应 PRD 的“任务创建核心链路”，先覆盖一句话、一张图与混合输入。</p>
        <div className="form-grid">
          <label className="field">
            <span>商品名称 / 一句话描述</span>
            <textarea rows={4} defaultValue="浴室防滑地垫，吸水快干，适合浴室门口" />
          </label>
          <label className="field">
            <span>商品类目</span>
            <select defaultValue="bath_mat">
              <option value="bath_mat">地垫</option>
              <option value="pet">宠物用品</option>
              <option value="storage">收纳用品</option>
            </select>
          </label>
          <label className="field">
            <span>目标平台</span>
            <select defaultValue="amazon">
              <option value="amazon">Amazon</option>
              <option value="shopify">Shopify</option>
              <option value="tiktok">TikTok Shop</option>
              <option value="temu">Temu</option>
            </select>
          </label>
          <label className="field">
            <span>输出语言</span>
            <select defaultValue="zh-CN">
              <option value="zh-CN">中文</option>
              <option value="en-US">英文</option>
            </select>
          </label>
          <label className="field">
            <span>风格偏好</span>
            <select defaultValue="conversion">
              <option value="simple">简洁</option>
              <option value="conversion">卖点型</option>
              <option value="premium">高级感</option>
            </select>
          </label>
          <label className="field">
            <span>参考图上传</span>
            <input type="file" />
          </label>
        </div>
      </section>

      <section className="card">
        <strong className="section-title">输出配置</strong>
        <div className="tag-row" style={{ marginBottom: 16 }}>
          <span className="tag">文本内容</span>
          <span className="tag">商品场景图</span>
          <span className="tag">白底尺寸图</span>
          <span className="tag">5 秒展示视频</span>
        </div>
        <div className="form-grid">
          <label className="field">
            <span>生成模式</span>
            <select defaultValue="quick">
              <option value="quick">快速模式</option>
              <option value="pro">专业模式</option>
            </select>
          </label>
          <label className="field">
            <span>场景图数量</span>
            <select defaultValue="6">
              <option value="4">4 张</option>
              <option value="6">6 张</option>
              <option value="8">8 张</option>
            </select>
          </label>
          <label className="field">
            <span>输出比例</span>
            <select defaultValue="1:1">
              <option value="1:1">1:1</option>
              <option value="4:5">4:5</option>
              <option value="16:9">16:9</option>
            </select>
          </label>
          <label className="field">
            <span>尺寸信息</span>
            <input type="text" defaultValue="50cm x 80cm" />
          </label>
        </div>
        <div className="button-row" style={{ marginTop: 20 }}>
          <a className="button" href="/tasks/task_0001">
            提交任务
          </a>
          <a className="button secondary" href="/">
            返回工作台
          </a>
        </div>
      </section>
    </div>
  );
}

