from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class DocumentBase(BaseModel):
    title: str = Field(..., description="Document title")
    content: str = Field(..., description="Document content")
    is_public: bool = Field(False, description="Whether document is public")
    tags: Optional[str] = Field(None, description="Comma-separated tags")


class Document(DocumentBase):
    id: Optional[int] = None
    user_id: int = Field(..., description="Owner user ID")
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
