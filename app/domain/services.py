from abc import ABC, abstractmethod
from typing import List, Optional
from .entities import User, Document, Embedding


class UserService(ABC):
    @abstractmethod
    async def create_user(self, email: str, username: str, full_name: Optional[str] = None) -> User:
        pass

    @abstractmethod
    async def get_user(self, user_id: int) -> Optional[User]:
        pass

    @abstractmethod
    async def authenticate_user(self, email: str, password: str) -> Optional[User]:
        pass

    @abstractmethod
    async def update_user(self, user: User) -> User:
        pass

    @abstractmethod
    async def delete_user(self, user_id: int) -> bool:
        pass


class DocumentService(ABC):
    @abstractmethod
    async def create_document(self, title: str, content: str, user_id: int, 
                            is_public: bool = False, tags: Optional[str] = None) -> Document:
        pass

    @abstractmethod
    async def get_document(self, document_id: int) -> Optional[Document]:
        pass

    @abstractmethod
    async def search_documents(self, query: str, user_id: Optional[int] = None) -> List[Document]:
        pass

    @abstractmethod
    async def update_document(self, document: Document) -> Document:
        pass

    @abstractmethod
    async def delete_document(self, document_id: int) -> bool:
        pass


class EmbeddingService(ABC):
    @abstractmethod
    async def create_embedding(self, document_id: int, content: str, model_name: str = "default") -> Embedding:
        pass

    @abstractmethod
    async def search_similar_documents(self, query: str, limit: int = 10) -> List[Document]:
        pass

    @abstractmethod
    async def get_document_embedding(self, document_id: int) -> Optional[Embedding]:
        pass
