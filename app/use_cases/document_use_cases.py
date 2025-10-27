from typing import List, Optional
from ..domain.entities import Document
from ..domain.repositories import DocumentRepository


class CreateDocumentUseCase:
    def __init__(self, document_repository: DocumentRepository):
        self.document_repository = document_repository

    async def execute(self, title: str, content: str, user_id: int, 
                     is_public: bool = False, tags: Optional[str] = None) -> Document:
        document = Document(
            title=title,
            content=content,
            user_id=user_id,
            is_public=is_public,
            tags=tags
        )
        
        return await self.document_repository.create(document)


class GetDocumentUseCase:
    def __init__(self, document_repository: DocumentRepository):
        self.document_repository = document_repository

    async def execute(self, document_id: int) -> Optional[Document]:
        return await self.document_repository.get_by_id(document_id)


class SearchDocumentsUseCase:
    def __init__(self, document_repository: DocumentRepository):
        self.document_repository = document_repository

    async def execute(self, query: str, user_id: Optional[int] = None) -> List[Document]:
        return await self.document_repository.search(query, user_id)


class UpdateDocumentUseCase:
    def __init__(self, document_repository: DocumentRepository):
        self.document_repository = document_repository

    async def execute(self, document: Document) -> Document:
        existing_document = await self.document_repository.get_by_id(document.id)
        if not existing_document:
            raise ValueError("Document not found")
        
        return await self.document_repository.update(document)


class DeleteDocumentUseCase:
    def __init__(self, document_repository: DocumentRepository):
        self.document_repository = document_repository

    async def execute(self, document_id: int) -> bool:
        existing_document = await self.document_repository.get_by_id(document_id)
        if not existing_document:
            raise ValueError("Document not found")
        
        return await self.document_repository.delete(document_id)


class GetUserDocumentsUseCase:
    def __init__(self, document_repository: DocumentRepository):
        self.document_repository = document_repository

    async def execute(self, user_id: int, skip: int = 0, limit: int = 100) -> List[Document]:
        return await self.document_repository.get_by_user_id(user_id, skip, limit)
