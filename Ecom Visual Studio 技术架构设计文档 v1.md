1. 文档目标

本文档用于定义 Ecom Visual Studio 的整体技术实现方案，覆盖：

前端架构
后端架构
AI 工作流编排架构
文件与媒体处理架构
核心数据模型与数据表设计
安全、性能、扩展性与运维方案

本文档面向：

产品负责人
全栈开发
后端/平台工程师
AI 应用工程师
测试与运维人员
2. 项目背景与目标

Ecom Visual Studio 是一款面向电商从业者的 Web 产品。用户输入一句话、一张图片，或附加更多商品参数后，系统自动生成适用于电商平台上架的完整内容：

文本生成
商品标题
卖点/短描述
长描述
属性参数
SEO/搜索关键词
多语言文案（后续可扩展）
图片生成
多张商品场景图
一张纯净白底/透明底商品图
带尺寸标注（中英）的规格图
复杂商品图扶正、去白边、抠图、画质优化
视频生成
约 5 秒的商品展示短视频
展示核心功能、材质、尺寸或场景卖点

平台需要支持在 .env 中自由配置和扩展模型供应商，并兼容以下协议生态：

OpenAI
Anthropic
Gemini
3. 设计原则
3.1 核心原则
模型解耦：上层业务与底层模型供应商解耦
工作流编排化：复杂生成任务以工作流组织，而不是写死流程
异步优先：图片、视频、批量生成全部采用异步任务架构
可追溯：每个任务、Prompt、模型参数、输出结果均可审计
高扩展：支持新增模型、新增任务类型、新增平台模板
成本可控：支持按任务记录 token、图片生成次数、视频耗时和成本
多租户预留：先做单租户实现，但表结构预留 workspace/team 扩展能力
3.2 非目标

当前版本不追求：

大规模实时协同编辑
完整 DAM（数字资产管理）系统
自研模型训练平台
电商平台全链路 ERP/OMS 集成
4. 总体架构概览
4.1 架构分层

整体采用 前后端分离 + 工作流引擎 + 对象存储 + 异步任务队列 的架构。

[Web Frontend]
   |
   v
[API Gateway / BFF]
   |
   +--------------------------+
   |                          |
   v                          v
[Application Service]     [Workflow Orchestrator]
   |                          |
   |                          +-------------------+
   |                                              |
   v                                              v
[PostgreSQL]                                 [Job Queue / Workers]
   |                                              |
   |                                              +------[Text Model Adapter]
   |                                              +------[Image Model Adapter]
   |                                              +------[Video Model Adapter]
   |                                              +------[Media Processing Worker]
   |
   v
[Redis]
   |
   v
[Object Storage (S3/OSS/MinIO)]
5. 技术选型建议
5.1 前端
推荐方案
框架：Next.js 15
语言：TypeScript
UI：Tailwind CSS + shadcn/ui
状态管理：Zustand / React Query
表单：React Hook Form + Zod
文件上传：Uppy 或原生直传
实时状态更新：SSE 优先，WebSocket 可后续扩展
原因
Next.js 适合快速构建 SaaS 类 Web 产品
TypeScript 有利于前后端 schema 对齐
React Query 非常适合任务轮询、任务详情、历史记录
Tailwind + shadcn/ui 可以快速做出专业后台系统
5.2 后端
推荐方案
API 框架：FastAPI
语言：Python 3.12+
ORM：SQLAlchemy 2.x
任务队列：Celery / RQ / Dramatiq
消息中间件：Redis（MVP），后续可升级 RabbitMQ/Kafka
数据库：PostgreSQL
对象存储：S3 兼容（AWS S3 / Cloudflare R2 / MinIO / 阿里云 OSS 兼容封装）
鉴权：JWT + Refresh Token
配置管理：Pydantic Settings + .env
原因
Python 适合 AI 能力接入、媒体处理、Prompt 编排
FastAPI 开发速度快，文档友好，适合中台接口
PostgreSQL 适合结构化业务数据 + JSONB 扩展字段
Redis 适合缓存、队列、任务状态加速
5.3 媒体处理
图片处理：Pillow、OpenCV、rembg、ImageMagick
视频处理：FFmpeg
OCR/尺寸识别（可选）：PaddleOCR / 文档类 OCR 服务
图像质量评估（可选）：自定义规则 + 质量检测模型
5.4 部署与运维
容器化：Docker
编排：Docker Compose（MVP）→ Kubernetes（增长后）
反向代理：Nginx / Traefik
日志：Loki / ELK
监控：Prometheus + Grafana
错误追踪：Sentry
CI/CD：GitHub Actions
6. 系统模块划分
6.1 前端模块
1）用户与权限
登录/注册
用户资料
API Key/模型配置管理（管理员）
套餐与额度展示
2）任务创建中心
文本生成任务
图片生成任务
视频生成任务
一键整包生成任务
3）输入面板
文本输入
图片上传
商品属性补充
类目选择
平台模板选择
语言选择
风格模板选择
4）任务结果中心
文本结果预览/复制
图片结果预览/下载/二次生成
视频结果预览/下载
失败重试
历史版本切换
5）历史记录
按任务维度查询
按商品维度聚合
删除历史
再生成
6）资产库
上传原图
生成图归档
视频归档
搜索与筛选
6.2 后端模块
1）Auth Service
用户认证
Token 签发/刷新
RBAC 基础权限
2）Project/Task Service
项目管理
任务创建
子任务拆分
状态机维护
3）Workflow Service
根据任务类型生成执行 DAG
编排依赖关系
推进节点状态
4）Model Gateway

统一封装不同模型协议，提供统一接口：

generate_text()
generate_image()
generate_video()
analyze_image()
5）Prompt Service
模板管理
Prompt 拼装
变量注入
Prompt 版本记录
6）Media Service
上传签名
文件元数据记录
图片处理
视频转码
缩略图生成
7）Billing/Usage Service
使用量记录
token 统计
模型成本统计
套餐额度控制
8）Audit & Log Service
API 调用日志
工作流节点日志
模型请求响应日志
错误栈与告警
7. 前端架构设计
7.1 页面结构建议
/app
  /login
  /dashboard
  /projects
  /projects/[id]
  /tasks
  /tasks/[id]
  /assets
  /templates
  /settings
  /billing
7.2 组件分层
页面层

负责：

路由
数据请求编排
页面级状态管理
业务组件层

例如：

TaskCreateForm
GenerationResultPanel
AssetUploader
WorkflowProgress
PromptTemplateSelector
基础组件层

例如：

Button
Dialog
Tabs
DataTable
FileDropzone
7.3 前端状态设计
服务端状态

用 React Query 管理：

任务列表
任务详情
结果详情
历史记录
用户配置
客户端状态

用 Zustand 管理：

创建任务表单草稿
当前选中的模板
上传中的文件状态
临时筛选条件
7.4 前后端交互方式
同步接口

用于：

创建项目
提交任务
查询任务列表
获取模板
获取资产详情
异步状态更新

建议优先采用 SSE
用于：

任务进度更新
节点执行状态更新
结果产出通知

原因：

比 WebSocket 简单
服务端实现更轻
足够满足任务进度推送
8. 后端架构设计
8.1 服务边界

MVP 建议先做 模块化单体，而不是一开始拆微服务。

模块化单体包含：
auth
users
projects
tasks
workflows
models
prompts
assets
billing
audit
为什么不先拆微服务
初期需求变化快
工作流和数据模型还在快速迭代
微服务会增加联调、部署、排障复杂度
何时演进为微服务

当满足以下条件之一时：

日均任务量显著增长
视频任务独立资源需求很高
团队人数增加到前后端/平台/AI 多组并行开发
某些模块需要单独弹性扩容
8.2 API 设计原则
REST 为主

核心资源：

/api/projects
/api/tasks
/api/workflows
/api/assets
/api/templates
/api/models
/api/usage
示例接口
创建任务

POST /api/tasks

{
  "project_id": "proj_xxx",
  "task_type": "bundle_generate",
  "input": {
    "title_hint": "浴室防滑地垫",
    "description": "吸水快干，适合浴室门口",
    "category": "bath_mat",
    "source_image_ids": ["asset_xxx"],
    "languages": ["zh-CN", "en-US"]
  },
  "options": {
    "generate_text": true,
    "generate_images": true,
    "generate_video": true,
    "image_scene_count": 6
  }
}
查询任务详情

GET /api/tasks/{task_id}

获取任务结果

GET /api/tasks/{task_id}/outputs

删除历史任务

DELETE /api/tasks/{task_id}

8.3 任务状态机

任务统一使用状态机控制：

draft
queued
running
partially_succeeded
succeeded
failed
cancelled

子任务/节点状态：

pending
ready
running
retrying
succeeded
failed
skipped
9. 模型接入架构
9.1 目标

统一不同供应商接口差异，屏蔽：

鉴权方式不同
请求参数不同
返回格式不同
同步/异步风格不同
9.2 统一抽象接口
class BaseModelAdapter(ABC):
    @abstractmethod
    async def generate_text(self, request: TextGenRequest) -> TextGenResponse:
        pass

    @abstractmethod
    async def generate_image(self, request: ImageGenRequest) -> ImageGenResponse:
        pass

    @abstractmethod
    async def generate_video(self, request: VideoGenRequest) -> VideoGenResponse:
        pass

    @abstractmethod
    async def analyze_image(self, request: ImageAnalyzeRequest) -> ImageAnalyzeResponse:
        pass
9.3 Adapter 实现
OpenAIAdapter
AnthropicAdapter
GeminiAdapter

未来可继续新增：

RunwayAdapter
PikaAdapter
ReplicateAdapter
FalAdapter
9.4 模型配置方式

.env 示例：

TEXT_PROVIDER=openai
TEXT_MODEL=gpt-4.1

IMAGE_PROVIDER=openai
IMAGE_MODEL=gpt-image-1

VIDEO_PROVIDER=custom
VIDEO_MODEL=kling-v1

OPENAI_API_KEY=xxx
ANTHROPIC_API_KEY=xxx
GEMINI_API_KEY=xxx
更推荐的正式实现

不仅支持 .env，还支持数据库动态配置：

环境默认配置
管理后台覆写配置
按租户/按工作区覆写配置
按任务类型路由模型
10. 工作流架构设计
10.1 为什么需要工作流

用户的一次“整包生成”并不是一个简单 API 调用，而是一系列步骤：

解析输入
提取商品信息
生成文案
生成多张场景图
生成白底/透明底图
生成尺寸标注图
生成短视频
汇总结果
记录成本与日志

这本质是一个 DAG 工作流。

10.2 工作流引擎建议

MVP 可采用两种方案：

方案 A：自研轻量工作流层

使用 PostgreSQL + Redis + Worker 实现

优点：

足够灵活
实现速度快
易于按产品逻辑定制
方案 B：接入成熟引擎

如：

Temporal
Prefect
Celery Canvas

建议：

MVP 先自研轻量工作流
中后期如复杂度上升，再迁移到 Temporal
10.3 工作流节点示例
Bundle Generate 工作流
Start
  |
  +--> Node A: Validate Input
  |
  +--> Node B: Analyze Product
  |
  +--> Node C1: Generate Listing Text
  |
  +--> Node C2: Generate Scene Images
  |
  +--> Node C3: Generate Clean Product Image
  |
  +--> Node C4: Generate Dimension Image
  |
  +--> Node C5: Generate Showcase Video
  |
  +--> Node D: Quality Check
  |
  +--> Node E: Aggregate Outputs
  |
 End
10.4 节点输入输出规范

每个节点统一：

输入
workflow_run_id
node_id
task_id
input_payload
context_payload
输出
status
output_payload
error_payload
metrics_payload

这样方便：

节点复用
失败重试
审计追踪
单节点重跑
10.5 重试与容错
可重试错误
模型供应商超时
限流
网络中断
临时对象存储失败
不可重试错误
输入参数非法
文件损坏
Prompt 模板缺失
用户额度不足
重试策略
指数退避
最大重试次数 3
支持人工重试单节点/整任务
11. 核心业务工作流
11.1 文本生成工作流
输入
商品标题/一句话描述
商品类目
用户指定语言
平台模板
流程
提取商品结构化信息
根据类目选择 Prompt 模板
生成标题、卖点、长描述、属性
执行结构化校验
保存结果
输出
标题
Bullet points
商品描述
关键词
属性 JSON
11.2 图片生成工作流
输入
原始商品图
类目
场景风格
图片数量
尺寸要求
流程
原图预处理
主体检测/抠图/去白边/扶正
场景 Prompt 构建
生成多张场景图
生成纯净商品图
生成尺寸标注图
质量评估与筛选
输出结果
输出
场景图 N 张
白底图 1 张
尺寸图 1 张
缩略图
元数据
11.3 视频生成工作流
输入
商品主体图
卖点文案
风格模板
视频时长
流程
生成视频脚本摘要
生成关键镜头描述
调用视频模型生成片段
FFmpeg 合成/转码
添加字幕（可选）
输出 MP4
输出
5 秒视频
视频封面
视频脚本 JSON
12. 数据库设计

数据库建议使用 PostgreSQL，所有主键可使用：

UUID
或
雪花 ID + 前缀字符串

建议业务展示层用前缀 ID，例如：

usr_
proj_
task_
wf_
asset_
12.1 users
字段	类型	说明
id	uuid	主键
email	varchar(255) unique	邮箱
password_hash	varchar(255)	密码哈希
name	varchar(100)	用户名
avatar_url	text	头像
status	varchar(20)	active / disabled
created_at	timestamptz	创建时间
updated_at	timestamptz	更新时间
12.2 workspaces

为未来团队协作预留。

字段	类型	说明
id	uuid	主键
name	varchar(100)	工作区名
owner_user_id	uuid	所有者
plan_type	varchar(50)	套餐
status	varchar(20)	状态
created_at	timestamptz	创建时间
updated_at	timestamptz	更新时间
12.3 projects

一个项目可对应一个商品或一个商品系列。

字段	类型	说明
id	uuid	主键
workspace_id	uuid	所属工作区
user_id	uuid	创建人
name	varchar(255)	项目名
category	varchar(100)	商品类目
description	text	描述
status	varchar(20)	active / archived
created_at	timestamptz	创建时间
updated_at	timestamptz	更新时间
12.4 assets

统一管理原图、生成图、视频、缩略图。

字段	类型	说明
id	uuid	主键
workspace_id	uuid	所属工作区
project_id	uuid	所属项目
uploader_user_id	uuid	上传者
asset_type	varchar(30)	original_image / generated_image / video / thumbnail / mask
file_name	varchar(255)	文件名
mime_type	varchar(100)	MIME
storage_provider	varchar(50)	s3 / oss / minio
storage_key	text	对象存储 key
file_size	bigint	文件大小
width	int	宽
height	int	高
duration_ms	int	视频时长
sha256	varchar(64)	文件哈希
source_task_id	uuid	来源任务
is_deleted	boolean	软删除
created_at	timestamptz	创建时间
updated_at	timestamptz	更新时间
12.5 tasks

任务主表。

字段	类型	说明
id	uuid	主键
workspace_id	uuid	所属工作区
project_id	uuid	所属项目
created_by	uuid	创建者
task_type	varchar(50)	text_generate / image_generate / video_generate / bundle_generate
status	varchar(30)	任务状态
input_payload	jsonb	用户输入
options_payload	jsonb	任务选项
result_summary	jsonb	结果摘要
error_payload	jsonb	错误信息
started_at	timestamptz	开始时间
finished_at	timestamptz	完成时间
deleted_at	timestamptz	软删除时间
created_at	timestamptz	创建时间
updated_at	timestamptz	更新时间
12.6 workflow_definitions

定义某类任务对应的工作流模板。

字段	类型	说明
id	uuid	主键
code	varchar(100) unique	例如 bundle_generate_v1
name	varchar(255)	名称
version	int	版本号
definition_json	jsonb	DAG 定义
is_active	boolean	是否启用
created_at	timestamptz	创建时间
12.7 workflow_runs

某个任务对应的一次工作流执行实例。

字段	类型	说明
id	uuid	主键
task_id	uuid	关联任务
workflow_definition_id	uuid	定义 ID
status	varchar(30)	running / succeeded / failed
context_payload	jsonb	全局上下文
started_at	timestamptz	开始时间
finished_at	timestamptz	完成时间
created_at	timestamptz	创建时间
12.8 workflow_nodes

工作流节点运行记录。

字段	类型	说明
id	uuid	主键
workflow_run_id	uuid	关联 workflow run
node_code	varchar(100)	节点编码
node_type	varchar(50)	model_call / media_process / qc / aggregate
status	varchar(30)	节点状态
input_payload	jsonb	输入
output_payload	jsonb	输出
error_payload	jsonb	错误
retry_count	int	重试次数
started_at	timestamptz	开始时间
finished_at	timestamptz	完成时间
created_at	timestamptz	创建时间


12.9 others
其他内容请基于之前的结构标准继续补充