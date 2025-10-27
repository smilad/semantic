from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List, Dict, Any
from ..schemas import SearchQuery, SimilaritySearch
from ..dependencies import get_document_repository, get_embedding_repository
from ...use_cases.semantic_search_use_cases import SemanticSearchUseCase
from ...infrastructure.services import SentenceTransformerSemanticSearch
from ...domain.repositories import DocumentRepository, EmbeddingRepository

router = APIRouter(prefix="/search", tags=["semantic-search"])

# Initialize semantic search service
semantic_search_service = SentenceTransformerSemanticSearch()


@router.post("/semantic", response_model=List[Dict[str, Any]])
async def semantic_search(
    search_query: SearchQuery,
    limit: int = Query(10, ge=1, le=50),
    document_repo: DocumentRepository = Depends(get_document_repository),
    embedding_repo: EmbeddingRepository = Depends(get_embedding_repository)
):
    """Search for documents using semantic similarity"""
    try:
        use_case = SemanticSearchUseCase(semantic_search_service, document_repo, embedding_repo)
        results = await use_case.search_similar_documents(search_query.query, limit)
        
        # Format results for API response
        formatted_results = []
        for result in results:
            formatted_results.append({
                "document": {
                    "id": result["document"].id,
                    "title": result["document"].title,
                    "content": result["document"].content,
                    "user_id": result["document"].user_id,
                    "is_public": result["document"].is_public,
                    "tags": result["document"].tags,
                    "created_at": result["document"].created_at,
                    "updated_at": result["document"].updated_at
                },
                "similarity": result["similarity"],
                "embedding_id": result["embedding"].id if result["embedding"] else None
            })
        
        return formatted_results
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Search failed: {str(e)}")


@router.post("/semantic/vector", response_model=List[Dict[str, Any]])
async def semantic_search_by_vector(
    search_data: SimilaritySearch,
    document_repo: DocumentRepository = Depends(get_document_repository),
    embedding_repo: EmbeddingRepository = Depends(get_embedding_repository)
):
    """Search for documents using a pre-computed vector"""
    try:
        use_case = SemanticSearchUseCase(semantic_search_service, document_repo, embedding_repo)
        
        # Get all documents and their embeddings
        documents = await document_repo.list_all()
        embeddings = []
        
        for document in documents:
            embedding = await embedding_repo.get_by_document_id(document.id)
            embeddings.append(embedding)
        
        # Perform semantic search with the provided vector
        results = await semantic_search_service.search_similar(
            query="",  # Not used when we have the vector directly
            documents=documents,
            embeddings=embeddings,
            limit=search_data.limit
        )
        
        # Format results for API response
        formatted_results = []
        for result in results:
            formatted_results.append({
                "document": {
                    "id": result["document"].id,
                    "title": result["document"].title,
                    "content": result["document"].content,
                    "user_id": result["document"].user_id,
                    "is_public": result["document"].is_public,
                    "tags": result["document"].tags,
                    "created_at": result["document"].created_at,
                    "updated_at": result["document"].updated_at
                },
                "similarity": result["similarity"],
                "embedding_id": result["embedding"].id if result["embedding"] else None
            })
        
        return formatted_results
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Vector search failed: {str(e)}")


@router.post("/create-with-embedding")
async def create_document_with_embedding(
    title: str,
    content: str,
    user_id: int = Query(..., description="User ID who owns the document"),
    is_public: bool = Query(True, description="Whether document is public"),
    document_repo: DocumentRepository = Depends(get_document_repository),
    embedding_repo: EmbeddingRepository = Depends(get_embedding_repository)
):
    """Create a document and automatically generate its embedding"""
    try:
        use_case = SemanticSearchUseCase(semantic_search_service, document_repo, embedding_repo)
        document = await use_case.create_document_with_embedding(
            title=title,
            content=content,
            user_id=user_id,
            is_public=is_public
        )
        
        return {
            "message": "Document created with embedding successfully",
            "document": {
                "id": document.id,
                "title": document.title,
                "content": document.content,
                "user_id": document.user_id,
                "is_public": document.is_public,
                "created_at": document.created_at
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create document: {str(e)}")


@router.get("/test-persian")
async def test_persian_search():
    """Test endpoint to verify Persian text processing"""
    try:
        # Test with Persian text
        test_text = "پیتزا خوشمزه"
        embedding = await semantic_search_service.generate_embedding(test_text)
        
        return {
            "message": "Persian text processing successful",
            "test_text": test_text,
            "embedding_dimension": len(embedding),
            "embedding_sample": embedding[:5]  # First 5 values
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Persian text test failed: {str(e)}")
