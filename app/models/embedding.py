from datetime import datetime
from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship
import json


class EmbeddingBase(SQLModel):
    model_name: str
    dimension: int


class EmbeddingModel(EmbeddingBase, table=True):
    __tablename__ = "embeddings"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    document_id: int = Field(foreign_key="documents.id")
    vector: str = Field(description="JSON string of vector")  # Store as JSON for SQLite compatibility
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    
    # Relationships
    document: Optional["DocumentModel"] = Relationship(back_populates="embedding")
    
    def get_vector(self) -> List[float]:
        """Get vector as list of floats"""
        return json.loads(self.vector) if self.vector else []
    
    def set_vector(self, vector_list: List[float]) -> None:
        """Set vector from list of floats"""
        self.vector = json.dumps(vector_list)


class EmbeddingCreate(EmbeddingBase):
    document_id: int
    vector: List[float]


class EmbeddingRead(EmbeddingBase):
    id: int
    document_id: int
    vector: List[float]
    created_at: datetime
    updated_at: Optional[datetime] = None
