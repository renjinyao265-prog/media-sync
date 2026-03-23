# Media-Sync

多平台内容发布 API 服务 - 一键发布到小红书、快手、抖音。

## 快速开始

```bash
# 安装依赖
pip install -r requirements.txt

# 启动服务
python main.py

# 访问
# - API 文档: http://localhost:8000/docs
# - 任务列表: http://localhost:8000/
```

## API 接口

- `POST /api/publish` - 创建发布任务
- `GET /api/tasks/{id}` - 查询任务状态
- `GET /api/tasks` - 列出所有任务
