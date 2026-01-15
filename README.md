# 旅游资讯服务系统 (Tour Info Service)

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![Vue](https://img.shields.io/badge/vue-3.x-green.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688.svg)

基于 B/S 架构的综合性旅游资讯服务平台，旨在为游客提供便捷的线路查询、景点推荐、酒店预订及旅游论坛服务，同时为管理员和企业用户提供高效的信息管理工具。

## 🌟 功能特性

*   **多角色权限系统**：支持普通用户、会员、企业用户、管理员及超级管理员五级权限管理。
*   **旅游资源管理**：涵盖旅游线路、景点、酒店、航班及导游信息的发布与展示。
*   **社区互动**：内置旅游论坛，支持会员发布游记、评论互动。
*   **资讯发布**：实时发布最新的旅游新闻与政策动态。
*   **智能推荐**：基于浏览热度的目的地与酒店推荐功能。
*   **安全认证**：采用 JWT (JSON Web Tokens) 进行无状态身份认证，支持图形验证码防护。

## 🛠 技术栈

### 后端 (Backend)
*   **核心框架**: FastAPI (Python)
*   **数据库**: MySQL 8.0+
*   **ORM**: SQLAlchemy 2.0+
*   **认证**: Python-Jose (JWT), Passlib (Bcrypt)
*   **数据验证**: Pydantic
*   **其他**: Uvicorn, Python-Multipart

### 前端 (Frontend)
*   **核心框架**: Vue 3
*   **构建工具**: Vite
*   **状态管理**: Pinia
*   **路由管理**: Vue Router 4
*   **网络请求**: Axios

## 🚀 快速开始

### 环境要求
*   Python 3.10+
*   Node.js 16+
*   MySQL 5.7/8.0

### 1. 后端设置

```bash
cd backend

# 创建并激活虚拟环境 (可选)
python -m venv venv
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate   # Windows

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp env_example .env
# 编辑 .env 文件，填入您的数据库连接信息
# MYSQL_USER=root
# MYSQL_PASSWORD=your_password
# ...

# 初始化数据库与测试数据
# 注意：此命令会尝试创建表并写入 fixtures.json 中的示例数据
python initial_data.py

# 启动服务
python main.py
```
后端服务将默认运行在 `http://localhost:8000`。

### 2. 前端设置

```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```
前端页面将默认运行在 `http://localhost:5173`。

## 📂 项目结构

```text
.
├── backend/                # 后端代码
│   ├── app/
│   │   ├── api/            # API 路由控制器
│   │   ├── core/           # 核心配置 (Security, Config)
│   │   ├── crud/           # 数据库 CRUD 操作层
│   │   ├── db/             # 数据库连接与初始化
│   │   ├── models/         # SQLAlchemy 数据模型
│   │   ├── schemas/        # Pydantic 数据验证模式
│   │   └── utils/          # 工具函数 (Captcha等)
│   ├── main.py             # 程序入口
│   ├── initial_data.py     # 数据初始化脚本
│   └── requirements.txt    # Python 依赖清单
├── frontend/               # 前端代码 (Vue 3)
│   ├── src/
│   │   ├── router/         # 路由配置
│   │   ├── stores/         # Pinia 状态管理
│   │   ├── views/          # 页面组件
│   │   └── App.vue         # 根组件
│   └── package.json        # Node 依赖清单
├── docs/                   # 项目文档与设计图 (UML, ER图)
└── README.md               # 项目说明文档
```

## 📝 接口文档

启动后端服务后，访问以下地址查看自动生成的交互式 API 文档：
*   **Swagger UI**: `http://localhost:8000/docs`
*   **ReDoc**: `http://localhost:8000/redoc`

## 📄 开源协议

本项目采用 [MIT License](LICENSE) 开源协议。

---
Copyright (c) 2026 Tour Info Service Team
