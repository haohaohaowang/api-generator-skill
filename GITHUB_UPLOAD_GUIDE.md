# GitHub 上传指南

本指南将帮助你将 `api-generator` skill 上传到 GitHub。

## 📦 准备工作

### 1. 检查文件结构

确保你的 `api-generator` 目录结构如下：

```
api-generator/
├── SKILL.md              # Skill 定义文件（必需）
├── README.md             # 项目说明文档
├── LICENSE               # 许可证
├── .gitignore           # Git 忽略配置
├── GITHUB_UPLOAD_GUIDE.md  # 本文件
├── api-generator.skill   # 打包后的 skill 文件
├── scripts/
│   └── generate.py      # 核心生成脚本
├── templates/
│   └── fastapi/
│       └── main.py.template
└── references/
    └── best-practices.md  # API 设计最佳实践
```

### 2. 创建 GitHub 仓库

#### 方法 A: 通过 GitHub 网站创建

1. 访问 [GitHub](https://github.com) 并登录
2. 点击右上角 `+` → `New repository`
3. 填写仓库信息：
   - **Repository name**: `api-generator-skill` (或你喜欢的名称)
   - **Description**: `REST API 快速生成器 - CodeBuddy Skill`
   - 选择 `Public` 或 `Private`
   - ✅ 勾选 `Add a README file` (可选，我们已经有了)
   - 点击 `Create repository`

#### 方法 B: 通过 GitHub CLI 创建

```bash
# 安装 GitHub CLI
# macOS: brew install gh
# Ubuntu: sudo apt install gh

# 登录 GitHub
gh auth login

# 创建仓库
gh repo create api-generator-skill --public --source=. --remote=origin --push
```

## 🚀 上传到 GitHub

### 方法 1: 使用 Git 命令行（推荐）

```bash
# 1. 进入 skill 目录
cd /workspace/api-generator

# 2. 初始化 Git 仓库
git init

# 3. 添加所有文件
git add .

# 4. 提交
git commit -m "🎉 Initial commit: REST API Generator Skill

- ✨ Support FastAPI, Express, Flask, Go Fiber
- 📦 Complete project scaffolding
- 📚 Best practices documentation
- 🔧 Command-line tool included"

# 5. 添加远程仓库（替换为你自己的仓库地址）
git remote add origin https://github.com/你的用户名/api-generator-skill.git

# 6. 推送到 GitHub
git branch -M main
git push -u origin main
```

### 方法 2: 使用 GitHub Desktop

1. 下载并安装 [GitHub Desktop](https://desktop.github.com/)
2. 登录你的 GitHub 账号
3. 点击 `File` → `Add Local Repository`
4. 选择 `/workspace/api-generator` 目录
5. 点击 `Publish repository`
6. 填写仓库名称，点击 `Publish Repository`

### 方法 3: 直接在 GitHub 网站上传

1. 在 GitHub 上创建新仓库（参考上面"创建 GitHub 仓库"部分）
2. 点击 `uploading an existing file` 链接
3. 拖拽所有文件到浏览器
4. 提交更改

## ✏️ 修改 README.md

上传前，记得修改 `README.md` 中的以下内容：

1. 将 `你的用户名` 替换为你的 GitHub 用户名
2. 将 `你的名字` 替换为你的真实姓名或昵称
3. 添加实际的安装示例和使用截图（可选）

可以使用以下命令批量替换：

```bash
# 替换用户名
sed -i 's/你的用户名/实际用户名/g' README.md

# 替换作者名字
sed -i 's/你的名字/实际名字/g' README.md
```

## 🎨 添加标签和描述

在 GitHub 仓库页面：

1. 点击右侧 `About` 区域的齿轮图标
2. 添加网站 URL（如果有）
3. 添加主题标签（Topics）:
   - `codebuddy`
   - `codebuddy-skill`
   - `api-generator`
   - `rest-api`
   - `fastapi`
   - `express`
   - `flask`
   - `go-fiber`
4. 点击 `Save changes`

## 📸 添加截图（可选但推荐）

1. 运行生成的 API 项目
2. 截图 API 文档页面（如 FastAPI 的 /docs 页面）
3. 在 README.md 中添加截图：

```markdown
## 截图

### FastAPI 自动生成的 API 文档

![FastAPI Docs](screenshots/fastapi-docs.png)

### 项目结构

![Project Structure](screenshots/project-structure.png)
```

## 🔧 测试安装

确保在上传前测试 skill 可以正常工作：

```bash
# 测试打包的 skill 文件
codebuddy skill install api-generator.skill

# 或在 CodeBuddy 中测试
# 打开 CodeBuddy，输入：
# "帮我创建一个 FastAPI 项目，名称是 test-api"
```

## 📝 创建 Release（可选）

1. 在 GitHub 仓库页面，点击右侧 `Releases` → `Create a new release`
2. 填写版本号：`v1.0.0`
3. 填写 Release 标题：`🎉 API Generator Skill v1.0.0`
4. 填写描述：
   ```markdown
   ## 🎉 首个版本发布！

   ### ✨ 功能特性
   - 支持 FastAPI、Express、Flask、Go Fiber 四大框架
   - 一键生成完整的 REST API 项目结构
   - 包含最佳实践文档和示例代码
   - 提供命令行工具，方便使用

   ### 📦 安装
   ```bash
   codebuddy skill install api-generator.skill
   ```

   ### 🚀 使用
   ```bash
   python scripts/generate.py --framework fastapi --name my-api
   ```
   ```
5. 附件添加 `api-generator.skill` 文件
6. 点击 `Publish release`

## 📢 分享你的 Skill

完成后，你可以：

1. **分享到 CodeBuddy 社区**
   - 访问 CodeBuddy 社区论坛
   - 发布你的 skill 介绍和使用方法

2. **添加到 CodeBuddy Skills 市场**（如果有的话）
   - 提交 PR 到官方 skills 仓库

3. **写一篇博客**
   - 介绍你创建这个 skill 的过程
   - 分享到 Dev.to、Medium 等平台

## 🛠️ 常见问题

### Q: 推送时提示 "Authentication failed"

**A**: 确保已配置 Git 用户名和邮箱：

```bash
git config --global user.name "你的用户名"
git config --global user.email "你的邮箱"
```

如果使用 HTTPS 推送，需要配置 Personal Access Token（不是密码）。

### Q: 如何更新已上传的 skill？

**A**:

```bash
# 修改文件后
git add .
git commit -m "✨ 添加新功能：xxx"
git push origin main
```

### Q: 如何删除敏感信息？

**A**: 如果意外提交了敏感信息：

```bash
# 使用 git filter-branch 或 BFG Repo-Cleaner
# 参考 GitHub 官方文档：https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository
```

## 📚 参考资料

- [GitHub 官方文档](https://docs.github.com/)
- [Git 备忘单](https://education.github.com/git-cheat-sheet-education.pdf)
- [Markdown 语法指南](https://www.markdownguide.org/)
- [Creating a new repository](https://docs.github.com/en/get-started/quickstart/create-a-repo)

---

**恭喜！你现在可以将你的 skill 分享给全世界的开发者了！ 🎉**
