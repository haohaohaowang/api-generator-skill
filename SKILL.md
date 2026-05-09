---
name: api-generator
description: REST API 快速生成器 - 自动生成 RESTful API 项目脚手架，支持 FastAPI、Express、Flask 等多种框架。当用户需要创建新的 API 项目、生成 API 端点代码、或搭建后端服务结构时使用此 skill。触发关键词：创建 API、生成接口、REST API 脚手架、后端项目初始化。
---

# REST API 快速生成器

快速生成生产级 RESTful API 项目结构的自动化工具。

## 概述

本 skill 提供完整的 API 项目生成工作流，支持多种主流框架，自动创建标准化的项目结构、配置文件和示例代码。

**适用场景：**
- 从零创建新的 API 项目
- 快速原型开发和 MVP 搭建
- 学习最佳实践项目结构
- 统一团队项目规范

## 支持的框架

| 框架 | 语言 | 特色功能 |
|------|------|----------|
| FastAPI | Python | 自动生成 OpenAPI 文档、类型提示、异步支持 |
| Express | Node.js | 中间件、路由、错误处理一体化 |
| Flask | Python | 轻量级、灵活可扩展 |
| Go Fiber | Go | 高性能、类似 Express 的 API |

## 快速开始

### 1. 生成新项目

使用 `scripts/generate.py` 脚本生成完整的 API 项目：

```bash
python3 scripts/generate.py --framework fastapi --name my-api --port 8000
```

**参数说明：**
- `--framework`: 框架类型 (fastapi/express/flask/go-fiber)
- `--name`: 项目名称
- `--port`: 服务端口 (默认: 8000)
- `--database`: 数据库类型 (sqlite/postgres/mongodb，可选)

### 2. 生成单个 API 端点

如果只想生成单个端点代码，可以直接请求：

**用户请求示例：**
- "帮我生成一个用户管理的 CRUD 接口"
- "创建一个 FastAPI 的登录端点"
- "生成 Express 的文件上传接口"

## 项目结构

生成的 FastAPI 项目结构示例：

```
my-api/
├── main.py              # 应用入口
├── requirements.txt     # 依赖列表
├── config.py           # 配置文件
├── app/
│   ├── __init__.py
│   ├── models/         # 数据模型
│   ├── routes/         # 路由定义
│   ├── schemas/        # Pydantic 模式
│   ├── services/       # 业务逻辑
│   └── utils/          # 工具函数
├── tests/              # 测试文件
└── README.md           # 项目文档
```

## 工作流程

### 场景 1：创建完整项目

1. **确定需求** - 询问用户框架选择、项目名称、功能需求
2. **生成项目** - 运行 `scripts/generate.py` 生成完整结构
3. **验证输出** - 检查生成的文件是否完整
4. **提供说明** - 输出启动命令和使用指南

### 场景 2：生成单个端点

1. **理解需求** - 明确端点功能、HTTP 方法、请求/响应格式
2. **选择模板** - 从 `templates/` 目录选择合适的代码模板
3. **生成代码** - 根据用户需求定制代码
4. **提供集成说明** - 说明如何将代码集成到现有项目

## 代码示例

### FastAPI 端点模板

```python
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/api/v1/items", tags=["items"])

class ItemCreate(BaseModel):
    name: str
    description: str | None = None
    price: float

@router.post("/")
async def create_item(item: ItemCreate):
    return {"message": "Item created", "item": item}

@router.get("/")
async def list_items():
    return {"items": []}
```

### Express 端点模板

```javascript
const express = require('express');
const router = express.Router();

router.post('/api/v1/items', async (req, res) => {
  try {
    const { name, description, price } = req.body;
    res.status(201).json({ message: 'Item created', item: req.body });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

router.get('/api/v1/items', async (req, res) => {
  res.json({ items: [] });
});

module.exports = router;
```

## 资源文件

### scripts/generate.py
核心生成脚本，支持命令行参数和交互式配置，自动创建完整的项目结构。

### templates/
包含多种框架的代码模板：
- `fastapi/` - FastAPI 项目模板
- `express/` - Express 项目模板
- `flask/` - Flask 项目模板
- `go-fiber/` - Go Fiber 项目模板

### references/best-practices.md
API 设计最佳实践和常见问题解答。

## 注意事项

1. **依赖安装** - 生成项目后，需先安装依赖才能运行
2. **环境变量** - 敏感信息（数据库密码等）应使用环境变量
3. **错误处理** - 生成的代码包含基础错误处理，生产环境需完善
4. **认证授权** - 示例代码中未包含认证，实际项目需添加

## 扩展使用

- **自定义模板** - 用户可以修改 `templates/` 中的模板文件
- **添加中间件** - 参考各框架的模板添加日志、CORS 等中间件
- **数据库集成** - 使用 `--database` 参数生成带数据库集成的项目
