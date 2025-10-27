from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api.routers import users, documents, embeddings, semantic_search
from .infrastructure.database import create_db_and_tables
from config import settings

# Create database tables
create_db_and_tables()

# Create FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="A FastAPI application with clean architecture for document embedding and search",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(users.router, prefix="/api/v1")
app.include_router(documents.router, prefix="/api/v1")
app.include_router(embeddings.router, prefix="/api/v1")
app.include_router(semantic_search.router, prefix="/api/v1")


@app.get("/")
async def root():
    return {
        "message": "Welcome to Embeder API",
        "version": settings.app_version,
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )
