from typing import List, Dict, Any
from ..domain.services import SemanticSearchService
from ..domain.repositories import DocumentRepository, EmbeddingRepository
from ..domain.entities import Document, Embedding


class SemanticSearchUseCase:
    def __init__(self, 
                 semantic_search_service: SemanticSearchService,
                 document_repository: DocumentRepository,
                 embedding_repository: EmbeddingRepository):
        self.semantic_search_service = semantic_search_service
        self.document_repository = document_repository
        self.embedding_repository = embedding_repository

    async def search_similar_documents(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Search for documents similar to the query using semantic similarity"""
        try:
            # Get all documents and their embeddings
            documents = await self.document_repository.list_all()
            embeddings = []
            
            for document in documents:
                embedding = await self.embedding_repository.get_by_document_id(document.id)
                embeddings.append(embedding)
            
            # Perform semantic search
            results = await self.semantic_search_service.search_similar(
                query=query,
                documents=documents,
                embeddings=embeddings,
                limit=limit
            )
            
            return results
            
        except Exception as e:
            print(f"Error in semantic search use case: {e}")
            return []

    async def create_document_with_embedding(self, title: str, content: str, 
                                           user_id: int, is_public: bool = True) -> Document:
        """Create a document and automatically generate its embedding"""
        try:
            # Create document
            document = Document(
                title=title,
                content=content,
                user_id=user_id,
                is_public=is_public
            )
            
            # Save document
            saved_document = await self.document_repository.create(document)
            
            # Generate embedding for the content
            embedding_vector = await self.semantic_search_service.generate_embedding(content)
            
            # Create embedding
            embedding = Embedding(
                document_id=saved_document.id,
                vector=embedding_vector,
                model_name=self.semantic_search_service.model_name,
                dimension=len(embedding_vector)
            )
            
            # Save embedding
            await self.embedding_repository.create(embedding)
            
            return saved_document
            
        except Exception as e:
            print(f"Error creating document with embedding: {e}")
            raise e

    async def search_by_venture(self, query: str, venture: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Search for documents in a specific venture category"""
        try:
            # Get documents filtered by venture (you can add venture field to Document entity)
            # For now, we'll search all documents
            documents = await self.document_repository.list_all()
            embeddings = []
            
            for document in documents:
                embedding = await self.embedding_repository.get_by_document_id(document.id)
                embeddings.append(embedding)
            
            # Perform semantic search
            results = await self.semantic_search_service.search_similar(
                query=query,
                documents=documents,
                embeddings=embeddings,
                limit=limit
            )
            
            # Filter by venture if needed (you can implement this based on your venture field)
            # For now, return all results
            return results
            
        except Exception as e:
            print(f"Error in venture search: {e}")
            return []
