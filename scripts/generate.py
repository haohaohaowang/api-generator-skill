#!/usr/bin/env python3
"""
REST API 项目生成器
支持 FastAPI、Express、Flask、Go Fiber 等多种框架
"""

import argparse
import os
import sys
from pathlib import Path
import shutil

class APIGenerator:
    def __init__(self, framework, project_name, port=8000, database=None):
        self.framework = framework.lower()
        self.project_name = project_name
        self.port = port
        self.database = database
        self.base_dir = Path(project_name)
        
    def generate(self):
        """生成项目"""
        if self.base_dir.exists():
            print(f"❌ 错误：目录 '{self.project_name}' 已存在")
            sys.exit(1)
            
        print(f"🚀 正在生成 {self.framework.upper()} 项目: {self.project_name}")
        
        # 创建项目目录
        self.base_dir.mkdir()
        
        # 根据框架生成对应结构
        if self.framework == "fastapi":
            self._generate_fastapi()
        elif self.framework == "express":
            self._generate_express()
        elif self.framework == "flask":
            self._generate_flask()
        elif self.framework == "go-fiber":
            self._generate_go_fiber()
        else:
            print(f"❌ 不支持的框架: {self.framework}")
            sys.exit(1)
            
        print(f"✅ 项目生成成功！")
        print(f"\n📂 项目位置: ./{self.project_name}")
        self._print_next_steps()
        
    def _generate_fastapi(self):
        """生成 FastAPI 项目"""
        # 创建目录结构
        (self.base_dir / "app" / "routes").mkdir(parents=True)
        (self.base_dir / "app" / "models").mkdir()
        (self.base_dir / "app" / "schemas").mkdir()
        (self.base_dir / "app" / "services").mkdir()
        (self.base_dir / "app" / "utils").mkdir()
        (self.base_dir / "tests").mkdir()
        
        # main.py
        (self.base_dir / "main.py").write_text(f'''from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import items

app = FastAPI(
    title="{self.project_name}",
    description="REST API built with FastAPI",
    version="1.0.0"
)

# CORS 配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(items.router, prefix="/api/v1")

@app.get("/")
async def root():
    return {{"message": "Welcome to {self.project_name} API"}}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port={self.port}, reload=True)
''')

        # requirements.txt
        (self.base_dir / "requirements.txt").write_text('''fastapi==0.104.1
uvicorn[standard]==0.24.0
pydantic==2.5.0
python-dotenv==1.0.0
''')
        
        if self.database == "postgres":
            with open(self.base_dir / "requirements.txt", "a") as f:
                f.write("sqlalchemy==2.0.23\npsycopg2-binary==2.9.9\n")
        elif self.database == "sqlite":
            with open(self.base_dir / "requirements.txt", "a") as f:
                f.write("sqlalchemy==2.0.23\n")
        
        # app/__init__.py
        (self.base_dir / "app" / "__init__.py").write_text("")
        
        # app/routes/items.py
        (self.base_dir / "app" / "routes" / "__init__.py").write_text("")
        (self.base_dir / "app" / "routes" / "items.py").write_text('''from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

router = APIRouter(prefix="/items", tags=["items"])

class ItemCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float

class ItemResponse(ItemCreate):
    id: int
    
    class Config:
        from_attributes = True

@router.post("/", response_model=dict)
async def create_item(item: ItemCreate):
    """创建新项目"""
    return {"message": "Item created successfully", "item": item.model_dump()}

@router.get("/", response_model=dict)
async def list_items():
    """获取项目列表"""
    return {"items": [], "total": 0}

@router.get("/{item_id}", response_model=dict)
async def get_item(item_id: int):
    """获取单个项目"""
    return {"item": {"id": item_id, "name": "Sample Item", "price": 0.0}}

@router.put("/{item_id}", response_model=dict)
async def update_item(item_id: int, item: ItemCreate):
    """更新项目"""
    return {"message": "Item updated successfully", "item": item.model_dump()}

@router.delete("/{item_id}")
async def delete_item(item_id: int):
    """删除项目"""
    return {"message": "Item deleted successfully"}
''')

        # .env.example
        (self.base_dir / ".env.example").write_text(f'''# 应用配置
APP_NAME={self.project_name}
DEBUG=True
PORT={self.port}

# 数据库配置 (如果使用)
# DATABASE_URL=sqlite:///./app.db
# DATABASE_URL=postgresql://user:password@localhost/dbname
''')

        # README.md
        (self.base_dir / "README.md").write_text(f'''# {self.project_name}

REST API built with FastAPI

## 快速开始

### 安装依赖

```bash
pip install -r requirements.txt
```

### 启动服务

```bash
python main.py
```

或使用 uvicorn:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port {self.port}
```

### 访问文档

- Swagger UI: http://localhost:{self.port}/docs
- ReDoc: http://localhost:{self.port}/redoc

## 项目结构

```
{self.project_name}/
├── main.py              # 应用入口
├── requirements.txt     # 依赖列表
├── .env.example        # 环境变量示例
├── app/
│   ├── routes/         # 路由定义
│   ├── models/         # 数据模型
│   ├── schemas/        # Pydantic 模式
│   ├── services/       # 业务逻辑
│   └── utils/          # 工具函数
└── tests/              # 测试文件
```

## API 端点

- `GET /` - 根路径
- `GET /api/v1/items` - 获取项目列表
- `POST /api/v1/items` - 创建新项目
- `GET /api/v1/items/{{id}}` - 获取单个项目
- `PUT /api/v1/items/{{id}}` - 更新项目
- `DELETE /api/v1/items/{{id}}` - 删除项目

## 开发

1. 复制 `.env.example` 为 `.env`
2. 修改环境变量配置
3. 开始开发！
''')

        # tests/test_main.py
        (self.base_dir / "tests" / "__init__.py").write_text("")
        (self.base_dir / "tests" / "test_main.py").write_text('''from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

def test_list_items():
    response = client.get("/api/v1/items")
    assert response.status_code == 200
    assert "items" in response.json()
''')

        # .gitignore
        (self.base_dir / ".gitignore").write_text('''# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
*.egg-info/
dist/
build/

# 环境变量
.env

# IDE
.vscode/
.idea/
*.swp
*.swo

# 数据库
*.db
*.sqlite

# 日志
*.log
''')
        
    def _generate_express(self):
        """生成 Express 项目"""
        # 创建目录结构
        (self.base_dir / "src" / "routes").mkdir(parents=True)
        (self.base_dir / "src" / "models").mkdir()
        (self.base_dir / "src" / "middleware").mkdir()
        (self.base_dir / "src" / "utils").mkdir()
        (self.base_dir / "tests").mkdir()
        
        # package.json
        (self.base_dir / "package.json").write_text(f'''{{
  "name": "{self.project_name}",
  "version": "1.0.0",
  "description": "REST API built with Express",
  "main": "src/index.js",
  "scripts": {{
    "start": "node src/index.js",
    "dev": "nodemon src/index.js",
    "test": "jest"
  }},
  "keywords": ["api", "express", "rest"],
  "author": "",
  "license": "MIT",
  "dependencies": {{
    "express": "^4.18.2",
    "cors": "^2.8.5",
    "dotenv": "^16.3.1",
    "morgan": "^1.10.0"
  }},
  "devDependencies": {{
    "nodemon": "^3.0.1",
    "jest": "^29.7.0",
    "supertest": "^6.3.3"
  }}
}}
''')
        
        # src/index.js
        (self.base_dir / "src" / "index.js").write_text(f'''const express = require('express');
const cors = require('cors');
const morgan = require('morgan');
const itemsRouter = require('./routes/items');

const app = express();
const PORT = process.env.PORT || {self.port};

// 中间件
app.use(cors());
app.use(morgan('dev'));
app.use(express.json());
app.use(express.urlencoded({{ extended: true }}));

// 路由
app.get('/', (req, res) => {{
  res.json({{ message: 'Welcome to {self.project_name} API' }});
}});

app.use('/api/v1/items', itemsRouter);

// 错误处理
app.use((err, req, res, next) => {{
  console.error(err.stack);
  res.status(500).json({{ error: 'Something went wrong!' }});
}});

// 404
app.use((req, res) => {{
  res.status(404).json({{ error: 'Route not found' }});
}});

app.listen(PORT, () => {{
  console.log(`🚀 Server running on http://localhost:${{PORT}}`);
}});

module.exports = app;
''')

        # src/routes/items.js
        (self.base_dir / "src" / "routes" / "items.js").write_text('''const express = require('express');
const router = express.Router();

// 获取项目列表
router.get('/', (req, res) => {
  res.json({ items: [], total: 0 });
});

// 创建项目
router.post('/', (req, res) => {
  const { name, description, price } = req.body;
  res.status(201).json({
    message: 'Item created successfully',
    item: req.body
  });
});

// 获取单个项目
router.get('/:id', (req, res) => {
  const { id } = req.params;
  res.json({
    item: { id, name: 'Sample Item', price: 0.0 }
  });
});

// 更新项目
router.put('/:id', (req, res) => {
  const { id } = req.params;
  res.json({
    message: 'Item updated successfully',
    item: req.body
  });
});

// 删除项目
router.delete('/:id', (req, res) => {
  res.json({ message: 'Item deleted successfully' });
});

module.exports = router;
''')

        # .env.example
        (self.base_dir / ".env.example").write_text(f'''PORT={self.port}
NODE_ENV=development
''')

        # README.md
        (self.base_dir / "README.md").write_text(f'''# {self.project_name}

REST API built with Express.js

## 快速开始

### 安装依赖

```bash
npm install
```

### 启动服务

开发模式（自动重启）:
```bash
npm run dev
```

生产模式:
```bash
npm start
```

### 访问服务

API 地址: <ADDRESS_REMOVED>
Health Check: <ADDRESS_REMOVED>

## 项目结构

```
{self.project_name}/
├── src/
│   ├── index.js       # 应用入口
│   ├── routes/        # 路由定义
│   ├── models/        # 数据模型
│   ├── middleware/    # 中间件
│   └── utils/         # 工具函数
├── tests/             # 测试文件
├── package.json       # 依赖配置
└── .env.example      # 环境变量示例
```

## API 端点

- `GET /` - 根路径
- `GET /api/v1/items` - 获取项目列表
- `POST /api/v1/items` - 创建新项目
- `GET /api/v1/items/:id` - 获取单个项目
- `PUT /api/v1/items/:id` - 更新项目
- `DELETE /api/v1/items/:id` - 删除项目

## 开发

1. 复制 `.env.example` 为 `.env`
2. 修改环境变量配置
3. 运行 `npm run dev` 开始开发
4. 代码改动会自动重启服务

## 测试

```bash
npm test
```
''')

        # .gitignore
        (self.base_dir / ".gitignore").write_text('''# Node
node_modules/
npm-debug.log*
yarn-debug.log*
yarn-error.log*

# 环境变量
.env
.<环境变量>

# 构建输出
dist/
build/

# IDE
.vscode/
.idea/
*.swp
*.swo

# 日志
*.log
logs/
''')
        
    def _generate_flask(self):
        """生成 Flask 项目"""
        # 创建目录结构
        (self.base_dir / "app" / "routes").mkdir(parents=True)
        (self.base_dir / "app" / "models").mkdir()
        (self.base_dir / "app" / "utils").mkdir()
        (self.base_dir / "tests").mkdir()
        
        # app/__init__.py
        (self.base_dir / "app" / "__init__.py").write_text(f'''from flask import Flask
from flask_cors import CORS
from app.routes import items

def create_app():
    app = Flask(__name__)
    
    # 配置
    app.config['JSON_AS_ASCII'] = False
    
    # CORS
    CORS(app)
    
    # 注册蓝图
    app.register_blueprint(items.bp, url_prefix='/api/v1')
    
    @app.route('/')
    def root():
        return {{"message": "Welcome to {self.project_name} API"}}
    
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port={self.port}, debug=True)
''')

        # requirements.txt
        (self.base_dir / "requirements.txt").write_text('''flask==3.0.0
flask-cors==4.0.0
python-dotenv==1.0.0
pytest==7.4.3
''')

        # app/routes/items.py
        (self.base_dir / "app" / "routes" / "__init__.py").write_text("")
        (self.base_dir / "app" / "routes" / "items.py").write_text('''from flask import Blueprint, request, jsonify

bp = Blueprint('items', __name__, url_prefix='/items')

@bp.route('/', methods=['GET'])
def list_items():
    """获取项目列表"""
    return jsonify({"items": [], "total": 0})

@bp.route('/', methods=['POST'])
def create_item():
    """创建新项目"""
    data = request.get_json()
    return jsonify({
        "message": "Item created successfully",
        "item": data
    }), 201

@bp.route('/<int:item_id>', methods=['GET'])
def get_item(item_id):
    """获取单个项目"""
    return jsonify({
        "item": {"id": item_id, "name": "Sample Item", "price": 0.0}
    })

@bp.route('/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    """更新项目"""
    data = request.get_json()
    return jsonify({
        "message": "Item updated successfully",
        "item": data
    })

@bp.route('/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    """删除项目"""
    return jsonify({"message": "Item deleted successfully"})
''')

        # run.py
        (self.base_dir / "run.py").write_text('''from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
''')

        # README.md
        readme_content = f'''# {self.project_name}

REST API built with Flask

## 快速开始

### 安装依赖

```bash
pip install -r requirements.txt
```

### 启动服务

```bash
python run.py
```

或

```bash
flask --app app run --debug
```

### 访问服务

API 地址: <ADDRESS_REMOVED>

## 项目结构

```
{self.project_name}/
├── run.py             # 应用入口
├── requirements.txt   # 依赖列表
├── app/
│   ├── __init__.py   # 应用工厂
│   ├── routes/       # 路由定义
│   ├── models/       # 数据模型
│   └── utils/        # 工具函数
└── tests/            # 测试文件
```

## API 端点

- `GET /` - 根路径
- `GET /api/v1/items` - 获取项目列表
- `POST /api/v1/items` - 创建新项目
- `GET /api/v1/items/{{id}}` - 获取单个项目
- `PUT /api/v1/items/{{id}}` - 更新项目
- `DELETE /api/v1/items/{{id}}` - 删除项目
'''
        (self.base_dir / "README.md").write_text(readme_content)
        
    def _generate_go_fiber(self):
        """生成 Go Fiber 项目"""
        # 创建目录结构
        (self.base_dir / "handlers").mkdir(parents=True)
        (self.base_dir / "models").mkdir()
        (self.base_dir / "routes").mkdir()
        (self.base_dir / "middleware").mkdir()
        (self.base_dir / "utils").mkdir()
        
        # go.mod
        (self.base_dir / "go.mod").write_text(f'''module {self.project_name}

go 1.21

require (
    github.com/gofiber/fiber/v2 v2.52.0
    github.com/joho/godotenv v1.5.1
)
''')

        # main.go
        (self.base_dir / "main.go").write_text(f'''package main

import (
    "log"
    "os"
    "github.com/gofiber/fiber/v2"
    "github.com/gofiber/fiber/v2/middleware/cors"
    "github.com/gofiber/fiber/v2/middleware/logger"
    "{self.project_name}/routes"
)

func main() {{
    app := fiber.New(fiber.Config{{
        AppName: "{self.project_name}",
    }})

    // 中间件
    app.Use(cors.New())
    app.Use(logger.New())

    // 路由
    app.Get("/", func(c *fiber.Ctx) error {{
        return c.JSON(fiber.Map{{
            "message": "Welcome to {self.project_name} API",
        }})
    }})

    routes.SetupItemRoutes(app)

    // 启动服务
    port := os.Getenv("PORT")
    if port == "" {{
        port = "{self.port}"
    }}

    log.Printf("🚀 Server running on http://localhost:%s", port)
    log.Fatal(app.Listen(":" + port))
}}
''')

        # routes/items.go
        (self.base_dir / "routes" / "items.go").write_text('''package routes

import (
    "github.com/gofiber/fiber/v2"
)

func SetupItemRoutes(app *fiber.App) {
    items := app.Group("/api/v1/items")

    items.Get("/", getItems)
    items.Post("/", createItem)
    items.Get("/:id", getItem)
    items.Put("/:id", updateItem)
    items.Delete("/:id", deleteItem)
}

func getItems(c *fiber.Ctx) error {
    return c.JSON(fiber.Map{
        "items": []string{},
        "total": 0,
    })
}

func createItem(c *fiber.Ctx) error {
    return c.Status(201).JSON(fiber.Map{
        "message": "Item created successfully",
    })
}

func getItem(c *fiber.Ctx) error {
    id := c.Params("id")
    return c.JSON(fiber.Map{
        "item": fiber.Map{
            "id":   id,
            "name": "Sample Item",
        },
    })
}

func updateItem(c *fiber.Ctx) error {
    return c.JSON(fiber.Map{
        "message": "Item updated successfully",
    })
}

func deleteItem(c *fiber.Ctx) error {
    return c.JSON(fiber.Map{
        "message": "Item deleted successfully",
    })
}
''')

        # README.md
        (self.base_dir / "README.md").write_text(f'''# {self.project_name}

REST API built with Go Fiber

## 快速开始

### 安装依赖

```bash
go mod download
```

### 启动服务

```bash
go run main.go
```

或编译后运行:

```bash
go build -o {self.project_name}
./{self.project_name}
```

### 访问服务

API 地址: <ADDRESS_REMOVED>

## 项目结构

```
{self.project_name}/
├── main.go           # 应用入口
├── go.mod           # Go 模块配置
├── routes/          # 路由定义
├── handlers/        # 请求处理器
├── models/          # 数据模型
├── middleware/      # 中间件
└── utils/           # 工具函数
```

## API 端点

- `GET /` - 根路径
- `GET /api/v1/items` - 获取项目列表
- `POST /api/v1/items` - 创建新项目
- `GET /api/v1/items/:id` - 获取单个项目
- `PUT /api/v1/items/:id` - 更新项目
- `DELETE /api/v1/items/:id` - 删除项目

## 开发

1. 安装 Go 1.21+
2. 运行 `go mod download` 安装依赖
3. 运行 `go run main.go` 启动服务
4. 开始开发！

## 构建

```bash
go build -o {self.project_name}
```
''')
        
    def _print_next_steps(self):
        """打印后续步骤"""
        print(f"\n📋 后续步骤:")
        print(f"   1. cd {self.project_name}")
        
        if self.framework == "fastapi":
            print(f"   2. pip install -r requirements.txt")
            print(f"   3. python main.py")
            print(f"   4. 访问 http://localhost:{self.port}/docs 查看 API 文档")
        elif self.framework == "express":
            print(f"   2. npm install")
            print(f"   3. npm run dev")
            print(f"   4. 访问 <ADDRESS_REMOVED>")
        elif self.framework == "flask":
            print(f"   2. pip install -r requirements.txt")
            print(f"   3. python run.py")
            print(f"   4. 访问 <ADDRESS_REMOVED>")
        elif self.framework == "go-fiber":
            print(f"   2. go mod download")
            print(f"   3. go run main.go")
            print(f"   4. 访问 <ADDRESS_REMOVED>")


def main():
    parser = argparse.ArgumentParser(
        description="REST API 项目生成器",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python generate.py --framework fastapi --name my-api
  python generate.py --framework express --name my-api --port 3000
  python generate.py --framework flask --name my-api --database sqlite
        """
    )
    
    parser.add_argument(
        "--framework",
        "-f",
        required=True,
        choices=["fastapi", "express", "flask", "go-fiber"],
        help="框架类型"
    )
    
    parser.add_argument(
        "--name",
        "-n",
        required=True,
        help="项目名称"
    )
    
    parser.add_argument(
        "--port",
        "-p",
        type=int,
        default=8000,
        help="服务端口 (默认: 8000)"
    )
    
    parser.add_argument(
        "--database",
        "-d",
        choices=["sqlite", "postgres", "mongodb"],
        help="数据库类型 (可选)"
    )
    
    args = parser.parse_args()
    
    generator = APIGenerator(
        framework=args.framework,
        project_name=args.name,
        port=args.port,
        database=args.database
    )
    
    generator.generate()


if __name__ == "__main__":
    main()
