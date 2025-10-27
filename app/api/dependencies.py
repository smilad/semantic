from fastapi import Depends
from sqlmodel import Session
from ..infrastructure.database import get_db
from ..infrastructure.repositories import (
    SQLModelUserRepository,
    SQLModelDocumentRepository,
    SQLModelEmbeddingRepository
)
from ..domain.repositories import UserRepository, DocumentRepository, EmbeddingRepository


def get_user_repository(db: Session = Depends(get_db)) -> UserRepository:
    return SQLModelUserRepository(db)


def get_document_repository(db: Session = Depends(get_db)) -> DocumentRepository:
    return SQLModelDocumentRepository(db)


def get_embedding_repository(db: Session = Depends(get_db)) -> EmbeddingRepository:
    return SQLModelEmbeddingRepository(db)
