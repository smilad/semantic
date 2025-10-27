# Embeder API

A FastAPI application with clean architecture for document embedding and search functionality.

## Features

- **Clean Architecture**: Domain-driven design with separation of concerns
- **FastAPI**: Modern, fast web framework for building APIs
- **SQLAlchemy**: Powerful ORM for database operations
- **PostgreSQL**: Robust relational database
- **Docker**: Containerized application for easy deployment
- **Pydantic**: Data validation and serialization

## Project Structure

```
embeder/
├── app/
│   ├── api/                    # API layer
│   │   ├── routers/           # API endpoints
│   │   ├── schemas.py         # Pydantic models
│   │   └── dependencies.py    # Dependency injection
│   ├── domain/                # Domain layer
│   │   ├── entities.py        # Domain entities
│   │   ├── repositories.py    # Repository interfaces
│   │   └── services.py        # Service interfaces
│   ├── use_cases/             # Use cases layer
│   │   ├── user_use_cases.py
│   │   ├── document_use_cases.py
│   │   └── embedding_use_cases.py
│   ├── infrastructure/        # Infrastructure layer
│   │   ├── database.py        # Database configuration
│   │   ├── models.py          # SQLAlchemy models
│   │   └── repositories.py    # Repository implementations
│   └── main.py               # FastAPI application
├── config.py                 # Configuration settings
├── requirements.txt          # Python dependencies
├── Dockerfile               # Docker configuration
├── docker-compose.yml       # Docker Compose setup
└── README.md               # This file
```

## Getting Started

### Prerequisites

- Python 3.11+
- Docker and Docker Compose
- PostgreSQL (if running locally)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd embeder
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

### Running with Docker

1. Start the services:
```bash
docker-compose up -d
```

2. The API will be available at `http://localhost:8000`

### Running Locally

1. Start PostgreSQL database
2. Update `config.py` with your database URL
3. Run the application:
```bash
python -m app.main
```

## API Documentation

Once the application is running, you can access:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## API Endpoints

### Users
- `POST /api/v1/users/` - Create user
- `GET /api/v1/users/{user_id}` - Get user by ID
- `PUT /api/v1/users/{user_id}` - Update user
- `DELETE /api/v1/users/{user_id}` - Delete user
- `GET /api/v1/users/` - List users

### Documents
- `POST /api/v1/documents/` - Create document
- `GET /api/v1/documents/{document_id}` - Get document by ID
- `PUT /api/v1/documents/{document_id}` - Update document
- `DELETE /api/v1/documents/{document_id}` - Delete document
- `GET /api/v1/documents/` - List user documents
- `POST /api/v1/documents/search` - Search documents

### Embeddings
- `POST /api/v1/embeddings/` - Create embedding
- `GET /api/v1/embeddings/document/{document_id}` - Get document embedding
- `POST /api/v1/embeddings/search/similar` - Search similar documents
- `DELETE /api/v1/embeddings/document/{document_id}` - Delete embedding

## Development

### Running Tests

```bash
pytest
```

### Cleaning Cache Files

To clean up Python cache files and `__pycache__` directories:

```bash
python clean_cache.py
```

This will remove all `__pycache__` directories and `.pyc` files from your project (excluding the virtual environment).

### Database Migrations

The application uses SQLModel with automatic table creation. For production, consider using Alembic for migrations.

## Architecture

This project follows Clean Architecture principles:

1. **Domain Layer**: Contains business entities, repository interfaces, and service interfaces
2. **Use Cases Layer**: Contains application-specific business rules
3. **Infrastructure Layer**: Contains implementations of repositories and external services
4. **API Layer**: Contains FastAPI routes, schemas, and dependency injection

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

This project is licensed under the MIT License.
