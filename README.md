# 🚀 TaskFlow API

> A high-performance, modular RESTful API for multi-tenant Workspace and Task Management built with **FastAPI**, **SQLAlchemy 2.0**, and **Pydantic v2**.

---

## 📌 Features

- **Robust Authentication & Authorization**: Secure JWT Bearer tokens with strict user scoping (RBAC / Owner Isolation).
- **Relational Data Modeling**: SQLAlchemy 2.0 (Sync) with explicit ORM relationships, Cascades, and Alembic database migrations.
- **Hierarchical Scoping**: Workspaces ➔ Projects ➔ Tasks & Comments.
- **Advanced Task Operations**: Filtering (by status, priority), keyword search, and pagination.
- **Layered Architecture**: Clean separation between Routers, Schemas, Services (Business Logic), and Models.
- **Automated Testing Suite**: High coverage integration and permission tests powered by `pytest` and in-memory SQLite.
- **Interactive Documentation**: Auto-generated OpenAPI / Swagger UI specs.

---

## 🛠️ Tech Stack

- **Framework**: Python 3.12+, FastAPI
- **Database / ORM**: SQLite, SQLAlchemy 2.0, Alembic
- **Validation**: Pydantic v2, Pydantic Settings
- **Security**: PyJWT / python-jose, bcrypt
- **Testing**: Pytest, HTTPX

---

## ⚡ Quick Start

### 1. Clone & Setup Virtual Environment
```bash
git clone https://github.com/imnima2005/taskflow-api.git
cd taskflow-api
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure Environment Variables
```bash
cp .env.example .env
```

### 3. Apply Migrations
```bash
alembic upgrade head
```

### 4.Run development server
```bash
uvicorn app.main:app --reload
```
Navigate to http://127.0.0.1:8000/docs to interact with Swagger UI.