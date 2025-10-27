from abc import ABC, abstractmethod
from typing import List, Optional
from .entities import User, Document, Embedding


class UserRepository(ABC):
    @abstractmethod
    async def create(self, user: User) -> User:
        pass

    @abstractmethod
    async def get_by_id(self, user_id: int) -> Optional[User]:
        pass

    @abstractmethod
    async def get_by_email(self, email: str) -> Optional[User]:
        pass

    @abstractmethod
    async def get_by_username(self, username: str) -> Optional[User]:
        pass

    @abstractmethod
    async def update(self, user: User) -> User:
        pass

    @abstractmethod
    async def delete(self, user_id: int) -> bool:
        pass

    @abstractmethod
    async def list(self, skip: int = 0, limit: int = 100) -> List[User]:
        pass


class DocumentRepository(ABC):
    @abstractmethod
    async def create(self, document: Document) -> Document:
        pass

    @abstractmethod
    async def get_by_id(self, document_id: int) -> Optional[Document]:
        pass

    @abstractmethod
    async def get_by_user_id(self, user_id: int, skip: int = 0, limit: int = 100) -> List[Document]:
        pass

    @abstractmethod
    async def search(self, query: str, user_id: Optional[int] = None) -> List[Document]:
        pass

    @abstractmethod
    async def update(self, document: Document) -> Document:
        pass

    @abstractmethod
    async def delete(self, document_id: int) -> bool:
        pass

    @abstractmethod
    async def list_all(self, skip: int = 0, limit: int = 1000) -> List[Document]:
        pass


class EmbeddingRepository(ABC):
    @abstractmethod
    async def create(self, embedding: Embedding) -> Embedding:
        pass

    @abstractmethod
    async def get_by_document_id(self, document_id: int) -> Optional[Embedding]:
        pass

    @abstractmethod
    async def search_similar(self, vector: List[float], limit: int = 10) -> List[Embedding]:
        pass

    @abstractmethod
    async def delete_by_document_id(self, document_id: int) -> bool:
        pass
