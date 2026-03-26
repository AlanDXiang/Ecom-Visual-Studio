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

## 进度表

| 模块 | 状态 | 进度 | 说明 |
| --- | --- | --- | --- |
| 产品文档对齐 | 已完成 | 100% | PRD、架构文档、MVP 清单已整理为实施计划 |
| 前端页面骨架 | 进行中 | 80% | 首页、任务详情、新建任务页已接现有接口，支持单图上传后创建任务 |
| 后端 API 骨架 | 进行中 | 62% | 已有任务、模型配置、工作流查询、节点详情和日志接口 |
| 数据库设计 | 进行中 | 65% | SQLAlchemy 实体、仓储层、Alembic 初始迁移已补齐，模板 `summary` 字段迁移已补齐 |
| 任务编排/状态流 | 进行中 | 60% | 已有工作流定义、运行实例、节点状态推进、节点详情与日志输出 |
| Redis/队列执行 | 进行中 | 30% | 已有 `thread/inline/rq` 三种执行模式和 RQ worker 入口 |
| 文本生成 | 进行中 | 45% | 已有统一模型网关、provider 路由、真实调用开关与 fallback 逻辑 |
| 图片生成/处理 | 进行中 | 55% | 已有统一图片 provider 网关、asset 上传、资产详情与下载链路 |
| 视频生成 | 进行中 | 35% | 已有统一视频 provider 抽象、视频服务与工作流节点 payload |
| 历史记录/下载 | 进行中 | 60% | 已支持历史任务页、资产库页、参考资产下载与基础筛选 |
| 模板中心 | 进行中 | 70% | 已切到数据库模板持久化，补齐模板 CRUD API、默认模板 seed 与前端类型/类目筛选 |
| 模型配置中心 | 进行中 | 25% | 已有配置抽象、base URL、真实调用开关和 .env 示例 |
| 运行环境与迁移 | 进行中 | 55% | 已有 `.env.example`、初始化脚本、Alembic 配置、worker 启动脚本，并支持模板默认数据初始化 |

## 当前已完成

- 前后端目录结构初始化
- FastAPI 应用入口、基础配置、领域模型与任务 API 骨架
- 模型 Provider 抽象层
- PostgreSQL 配置项、SQLAlchemy 实体、任务仓储层与 Alembic 初始迁移
- Bundle / Text / Image / Video 工作流模板与节点展开逻辑
- 任务创建后自动进入 dispatcher，并支持 `inline`、`thread`、`rq` 三种执行模式
- RQ worker 启动脚本与 Redis 配置项
- 文本模型统一网关，支持 OpenAI / Anthropic / Gemini provider 路由
- 未启用真实模型时自动 fallback 到本地结构化占位生成
- 任务工作流节点详情与执行日志接口
- 统一图片服务，覆盖场景图、纯净图、尺寸图输出，并接入图片 provider 网关
- 图片相关工作流节点会输出结构化 payload，便于前端展示
- Next.js 工作台、任务详情、新建任务页、历史任务页已接现有接口，支持单图上传、资产详情与原图下载
- 基于文档整理的 MVP 分阶段实施说明
- 模板中心已切到数据库持久化，支持默认模板 seed、列表筛选与基础 CRUD 管理接口

## 本地初始化建议

1. 复制 `apps/api/.env.example` 为 `apps/api/.env`
2. 准备 PostgreSQL 数据库
3. 如需队列模式，准备 Redis
4. 在 `apps/api` 安装依赖
5. 运行 `alembic upgrade head` 执行迁移，或临时执行 `python scripts/init_db.py`
6. 启动 FastAPI：`uvicorn app.main:app --reload`
7. 若 `EXECUTION_MODE=rq`，额外启动 worker：`python scripts/run_worker.py`
8. 若需要真实文本调用，配置 API Key 并把 `ENABLE_REAL_MODEL_CALLS=true`
9. 在 `apps/web` 安装依赖后启动 Next.js

## 里程碑判断

- 当前整体进度大致在 `78%`
- 已进入“前后端任务闭环联调阶段”
- 距离可用 MVP 还缺真实图片/视频 provider、更完整的资产管理与模板管理后台页面

## 下一步

1. 接真实图片 provider 和图片处理 provider
2. 补模板管理后台页面，接通模板 CRUD 操作
3. 接真实视频 provider
4. 完善资产管理与归档能力
