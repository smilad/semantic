from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field


class EmbeddingBase(BaseModel):
    model_name: str = Field(..., description="Model used for embedding")
    dimension: int = Field(..., description="Vector dimension")


class Embedding(EmbeddingBase):
    id: Optional[int] = None
    document_id: int = Field(..., description="Document ID")
    vector: List[float] = Field(..., description="Embedding vector")
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
