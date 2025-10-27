from datetime import datetime
from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship


class DocumentBase(SQLModel):
    title: str
    content: str
    is_public: bool = False
    tags: Optional[str] = None


class DocumentModel(DocumentBase, table=True):
    __tablename__ = "documents"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id")
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    
    # Relationships
    owner: Optional["UserModel"] = Relationship(back_populates="documents")
    embedding: Optional["EmbeddingModel"] = Relationship(back_populates="document")


class DocumentCreate(DocumentBase):
    user_id: int


class DocumentUpdate(SQLModel):
    title: Optional[str] = None
    content: Optional[str] = None
    is_public: Optional[bool] = None
    tags: Optional[str] = None


class DocumentRead(DocumentBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
