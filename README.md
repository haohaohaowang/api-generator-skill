# API Generator Skill

REST API 快速生成器 - 为 CodeBuddy 打造的技能插件 🚀

## 功能特性

- ⚡ **快速脚手架** - 一键生成完整的 REST API 项目结构
- 🎨 **多框架支持** - FastAPI、Express、Flask、Go Fiber
- 📦 **生产级代码** - 包含最佳实践的项目模板
- 🔧 **灵活配置** - 支持自定义端口、数据库等参数
- 📚 **完整文档** - 自动生成 README 和使用说明

## 支持的框架

| 框架 | 语言 | 特色 |
|------|------|------|
| **FastAPI** | Python | 自动 API 文档、类型提示、高性能 |
| **Express** | Node.js | 生态丰富、中间件系统完善 |
| **Flask** | Python | 轻量灵活、易于学习 |
| **Go Fiber** | Go | 高性能、类似 Express 的 API 设计 |

## 安装

### 方法 1: 从 .skill 文件安装

```bash
# 下载 api-generator.skill 文件后
codebuddy skill install api-generator.skill
```

### 方法 2: 从源码安装

```bash
git clone https://github.com/你的用户名/api-generator-skill.git
cd api-generator-skill
codebuddy skill install .
```

## 使用方法

### 在 CodeBuddy 中使用

直接对话即可触发：

```
用户: 帮我创建一个 FastAPI 项目，名称是 my-api
用户: 生成一个 Express 的 REST API 脚手架
用户: 创建一个 Flask 后端项目
```

### 命令行使用

```bash
# 生成 FastAPI 项目
python scripts/generate.py --framework fastapi --name my-api

# 生成 Express 项目
python scripts/generate.py --framework express --name my-api --port 3000

# 生成 Flask 项目（带 SQLite）
python scripts/generate.py --framework flask --name my-api --database sqlite

# 生成 Go Fiber 项目
python scripts/generate.py --framework go-fiber --name my-api
```

## 生成的项目结构

### FastAPI 项目

```
my-api/
├── main.py              # 应用入口
├── requirements.txt     # 依赖列表
├── .env.example        # 环境变量示例
├── .gitignore          # Git 忽略配置
├── README.md           # 项目文档
├── app/
│   ├── __init__.py
│   ├── routes/         # 路由定义
│   │   ├── __init__.py
│   │   └── items.py
│   ├── models/         # 数据模型
│   ├── schemas/        # Pydantic 模式
│   ├── services/       # 业务逻辑
│   └── utils/          # 工具函数
└── tests/
    ├── __init__.py
    └── test_main.py
```

## 示例

### 示例 1: 创建 FastAPI 项目

```bash
python scripts/generate.py --framework fastapi --name blog-api --port 8080
```

生成后：

```bash
cd blog-api
pip install -r requirements.txt
python main.py
```

访问 <ADDRESS_REMOVED> 查看交互式 API 文档 🎉

### 示例 2: 创建 Express 项目

```bash
python scripts/generate.py --framework express --name ecommerce-api
```

生成后：

```bash
cd ecommerce-api
npm install
npm run dev
```

访问 <ADDRESS_REMOVED>

## 配置选项

| 参数 | 简写 | 必需 | 说明 |
|------|------|------|------|
| `--framework` | `-f` | ✅ | 框架类型 (fastapi/express/flask/go-fiber) |
| `--name` | `-n` | ✅ | 项目名称 |
| `--port` | `-p` | ❌ | 服务端口 (默认: 8000) |
| `--database` | `-d` | ❌ | 数据库类型 (sqlite/postgres/mongodb) |

## 项目特色

### ✨ 自动化配置

- CORS 已配置
- 错误处理中间件
- 日志系统（Express/Morgan, FastAPI 标准日志）
- 环境变量管理（.env 支持）
- .gitignore 已配置

### 📝 示例代码

每个生成的项目都包含：
- CRUD 操作的示例端点
- 完整的请求/响应示例
- 测试文件模板
- 详细的 README 文档

### 🔒 安全最佳实践

- 环境变量隔离敏感信息
- CORS 配置
- 输入验证示例
- 错误处理（不暴露内部错误）

## 开发

### 修改模板

编辑 `templates/` 目录下的模板文件来自定义生成的项目结构。

### 添加新框架支持

1. 在 `scripts/generate.py` 中添加新的生成方法
2. 在 `APIGenerator.generate()` 中添加框架选择逻辑
3. 在 `templates/` 中添加对应框架的模板文件

## 贡献

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件

## 作者

你的名字 - [@你的GitHub用户名](https://github.com/你的用户名)

## 致谢

- [CodeBuddy](https://codebuddy.woa.com) - 出色的 AI 编程助手
- 所有贡献者

## 更新日志

### v1.0.0 (2024-05-09)

- ✨ 初始版本发布
- ✅ 支持 FastAPI、Express、Flask、Go Fiber
- ✅ 完整的项目模板
- ✅ 命令行工具
- ✅ 最佳实践文档

---

**如果这个项目对你有帮助，请给它一个 ⭐️**
