# Media-Sync 项目记忆

**项目名**: media-sync（媒体同步）
**创建日期**: 2026-03-23
**项目类型**: HTTP API 服务

---

## 项目目标

创建一个 HTTP API 服务，接收标题、图片、视频，自动发布到小红书、快手、抖音三个平台，返回发布链接。

---

## 核心设计原则

1. **API 优先**: 为 Agent 调用设计（claude code / openclaw）
2. **插件化架构**: 平台发布器可插拔
3. **快速落地**: 先做 mock 版本，快速跑通流程
4. **不重复造轮子**: 使用成熟技术栈（FastAPI）

---

## 技术栈

| 组件 | 选型 |
|------|------|
| Web 框架 | FastAPI |
| 异步处理 | asyncio |
| 任务存储 | 内存（dict） |
| 模板引擎 | Jinja2 |

---

## API 接口

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/publish` | 创建发布任务 |
| GET | `/api/tasks/{id}` | 查询任务状态 |
| GET | `/api/tasks` | 列出所有任务 |
| GET | `/` | 任务列表页面 |
| GET | `/tasks/{id}` | 任务详情页面 |

---

## 项目结构

```
D:\media-sync\
├── CLAUDE.md                # 项目记忆（本文件）
├── README.md
├── requirements.txt
├── main.py
├── config.py
├── api/
├── core/
├── platforms/               # 平台发布器（插件化）
├── models/
└── templates/
```

---

## 重要文件说明

- `docs/superpowers/specs/2026-03-23-media-sync-design.md` - 完整设计文档

---

## 团队相关

**团队任务分工**（来自团队消息）：
- 轻量知识库开发&前后端对接：？
- openclaw多agent框架和skill开发：杨伟帆
- 视频传媒开发：冉泽睿
- **多媒介发布：任瑾瑶**（本项目）
- 平台后台数据获取，问答：卫淇悦

---

## 记住

- 不要重复造轮子
- API 优先
- 先做 mock 版本，快速落地
- 每一步都用 superpowers 技能沟通需求
