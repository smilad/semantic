# Clean Architecture Implementation

This project implements **Clean Architecture** principles with **SQLModel** (FastAPI's modern ORM) for optimal performance and maintainability.

## 🏗️ **Architecture Layers**

### 1. **Domain Layer** (`app/domain/`)
**Business entities and core business logic**
- `entities/` - Pure business entities (User, Document, Embedding)
- `repositories.py` - Repository interfaces (abstractions)
- `services.py` - Service interfaces (business rules)

### 2. **Use Cases Layer** (`app/use_cases/`)
**Application-specific business rules**
- `user_use_cases.py` - User management use cases
- `document_use_cases.py` - Document management use cases
- `embedding_use_cases.py` - Embedding management use cases

### 3. **Infrastructure Layer** (`app/infrastructure/`)
**External concerns and implementations**
- `database.py` - Database configuration and connection
- `repositories.py` - Repository implementations (SQLModel)

### 4. **Models Layer** (`app/models/`)
**SQLModel models for database operations**
- `user.py` - User models (Create, Read, Update, Delete)
- `document.py` - Document models
- `embedding.py` - Embedding models

### 5. **API Layer** (`app/api/`)
**Web interface and external communication**
- `routers/` - FastAPI route handlers
- `schemas.py` - API request/response schemas
- `dependencies.py` - Dependency injection

## 🚀 **Key Improvements**

### ✅ **SQLModel (FastAPI ORM)**
- **Faster than SQLAlchemy** - Built on top of SQLAlchemy with Pydantic integration
- **Type Safety** - Full type hints and validation
- **Auto-completion** - Better IDE support
- **Modern API** - Cleaner, more intuitive syntax

### ✅ **Proper Clean Architecture**
- **Entities in Domain** - Business entities separated from database models
- **Dependency Inversion** - High-level modules don't depend on low-level modules
- **Separation of Concerns** - Each layer has a single responsibility
- **Testability** - Easy to mock and test each layer independently

### ✅ **Separate Models Folder**
- **Database Models** - SQLModel models in `app/models/`
- **Domain Entities** - Pure business entities in `app/domain/entities/`
- **Clear Separation** - Database concerns separated from business logic

## 📁 **Project Structure**

```
embeder/
├── app/
│   ├── domain/                    # Domain Layer
│   │   ├── entities/              # Business entities
│   │   │   ├── user.py
│   │   │   ├── document.py
│   │   │   ├── embedding.py
│   │   │   └── __init__.py
│   │   ├── repositories.py        # Repository interfaces
│   │   └── services.py            # Service interfaces
│   ├── use_cases/                 # Use Cases Layer
│   │   ├── user_use_cases.py
│   │   ├── document_use_cases.py
│   │   └── embedding_use_cases.py
│   ├── models/                    # Models Layer (SQLModel)
│   │   ├── user.py
│   │   ├── document.py
│   │   ├── embedding.py
│   │   └── __init__.py
│   ├── infrastructure/            # Infrastructure Layer
│   │   ├── database.py
│   │   └── repositories.py
│   ├── api/                       # API Layer
│   │   ├── routers/
│   │   ├── schemas.py
│   │   └── dependencies.py
│   └── main.py
├── config.py
├── requirements.txt
└── test_app.py
```

## 🔄 **Data Flow**

1. **API Request** → Router receives HTTP request
2. **Dependency Injection** → Repository injected via FastAPI DI
3. **Use Case** → Business logic executed
4. **Repository** → Data access through SQLModel
5. **Database** → SQLite/PostgreSQL operations
6. **Response** → Data flows back through layers

## 🎯 **Benefits**

- **Maintainable** - Clear separation of concerns
- **Testable** - Each layer can be tested independently
- **Scalable** - Easy to add new features without affecting existing code
- **Fast** - SQLModel provides excellent performance
- **Type Safe** - Full type checking and validation
- **Modern** - Uses latest FastAPI and SQLModel features

## 🚀 **Getting Started**

```bash
# Install dependencies
pip install -r requirements.txt

# Run tests
python test_app.py

# Start server
python run.py

# Access API docs
open http://localhost:8000/docs
```

This architecture ensures your code is **clean**, **maintainable**, and **performant**! 🎉
