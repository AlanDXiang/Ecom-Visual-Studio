# MVP 实施计划

依据 [电商商品内容生成平台_prd_v_1.md](/E:/Projects/Ai/Ecom-Visual-Studio/电商商品内容生成平台_prd_v_1.md)、[Ecom Visual Studio 技术架构设计文档 v1.md](/E:/Projects/Ai/Ecom-Visual-Studio/Ecom%20Visual%20Studio%20技术架构设计文档%20v1.md) 与 [MVP 功能清单.md](/E:/Projects/Ai/Ecom-Visual-Studio/MVP%20功能清单.md) 整理。

## P0 基础工程

- 用户进入工作台并创建任务
- 任务支持文本、图片、混合输入
- 任务选项支持文本、场景图、纯净图、尺寸图、短视频
- 后端维护统一任务状态机
- 模型网关支持 OpenAI / Anthropic / Gemini 协议抽象

## 当前实现范围

- 工程骨架
- 前端页面骨架
- 后端接口骨架
- 核心 DTO / 域模型 / Provider 协议
- PostgreSQL 配置项与 SQLAlchemy 实体设计
- 任务仓储层与初始化脚本
- 面向平台和语言的文本输出占位生成
- 文档化后续迭代顺序

## 后续迭代顺序

1. 基础鉴权与用户体系
2. PostgreSQL 迁移体系与 Alembic
3. Redis 队列与工作流节点执行
4. 真实文本模型接入
5. 图片生成与图片处理链路
6. 视频生成链路
7. 历史记录、下载与资产归档
8. 模板中心与模型配置后台
