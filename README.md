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
- PostgreSQL 配置项、SQLAlchemy 实体与任务仓储层
- Next.js 工作台、新建任务页、任务详情页静态骨架
- 基于文档整理的 MVP 分阶段实施说明

## 本地初始化建议

1. 复制 `apps/api/.env.example` 为 `apps/api/.env`
2. 准备 PostgreSQL 数据库
3. 安装依赖后运行 `python apps/api/scripts/init_db.py` 初始化表结构
4. 再启动 FastAPI 与 Next.js

## 下一步

1. 接入 Redis 与异步任务编排
2. 打通真实文本生成链路
3. 打通图片生成、纯净图、尺寸图处理链路
4. 补齐历史记录、下载与模板中心
