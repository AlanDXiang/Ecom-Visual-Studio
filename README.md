# Ecom Visual Studio

基于 PRD 与技术架构文档初始化的 MVP 工程骨架。

当前仓库目标：

- `apps/web`：Next.js 15 Web 工作台
- `apps/api`：FastAPI 后端服务
- 优先落地 P0 所需的任务创建、模型配置抽象、任务状态管理与结果展示骨架

## 目录

```text
apps/
  api/    FastAPI backend
  web/    Next.js frontend
docs/     补充实现文档
```

## 当前已完成

- 前后端目录结构初始化
- FastAPI 应用入口、基础配置、领域模型与任务 API 骨架
- 模型 Provider 抽象层
- Next.js 工作台、新建任务页、任务详情页静态骨架
- 基于文档整理的 MVP 分阶段实施说明

## 下一步

1. 接入 PostgreSQL / Redis 与真实持久化
2. 接入异步任务队列与工作流执行器
3. 打通文本、图片、视频模型 Provider
4. 完成历史记录、下载、模板中心与管理员配置

