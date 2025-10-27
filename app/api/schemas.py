from ..models import (
    UserCreate, UserUpdate, UserRead,
    DocumentCreate, DocumentUpdate, DocumentRead,
    EmbeddingCreate, EmbeddingRead
)
from typing import Optional, List
from pydantic import BaseModel


class SearchQuery(BaseModel):
    query: str
    user_id: Optional[int] = None


class SimilaritySearch(BaseModel):
    vector: List[float]
    limit: int = 10


# Re-export model schemas for convenience
UserResponse = UserRead
DocumentResponse = DocumentRead
EmbeddingResponse = EmbeddingRead
