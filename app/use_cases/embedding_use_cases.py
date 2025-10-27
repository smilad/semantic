from typing import List, Optional
from ..domain.entities import Embedding, Document
from ..domain.repositories import EmbeddingRepository, DocumentRepository


class CreateEmbeddingUseCase:
    def __init__(self, embedding_repository: EmbeddingRepository):
        self.embedding_repository = embedding_repository

    async def execute(self, document_id: int, vector: List[float], 
                     model_name: str = "default", dimension: int = 384) -> Embedding:
        # Check if embedding already exists for this document
        existing_embedding = await self.embedding_repository.get_by_document_id(document_id)
        if existing_embedding:
            raise ValueError("Embedding already exists for this document")

        embedding = Embedding(
            document_id=document_id,
            vector=vector,
            model_name=model_name,
            dimension=dimension
        )
        
        return await self.embedding_repository.create(embedding)


class GetDocumentEmbeddingUseCase:
    def __init__(self, embedding_repository: EmbeddingRepository):
        self.embedding_repository = embedding_repository

    async def execute(self, document_id: int) -> Optional[Embedding]:
        return await self.embedding_repository.get_by_document_id(document_id)


class SearchSimilarDocumentsUseCase:
    def __init__(self, embedding_repository: EmbeddingRepository, 
                 document_repository: DocumentRepository):
        self.embedding_repository = embedding_repository
        self.document_repository = document_repository

    async def execute(self, query_vector: List[float], limit: int = 10) -> List[Document]:
        # Get similar embeddings
        similar_embeddings = await self.embedding_repository.search_similar(query_vector, limit)
        
        # Get corresponding documents
        documents = []
        for embedding in similar_embeddings:
            document = await self.document_repository.get_by_id(embedding.document_id)
            if document:
                documents.append(document)
        
        return documents


class DeleteEmbeddingUseCase:
    def __init__(self, embedding_repository: EmbeddingRepository):
        self.embedding_repository = embedding_repository

    async def execute(self, document_id: int) -> bool:
        return await self.embedding_repository.delete_by_document_id(document_id)
