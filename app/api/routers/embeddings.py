from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from ..schemas import EmbeddingCreate, EmbeddingResponse, SimilaritySearch, DocumentResponse
from ..dependencies import get_embedding_repository, get_document_repository
from ...use_cases.embedding_use_cases import (
    CreateEmbeddingUseCase,
    GetDocumentEmbeddingUseCase,
    SearchSimilarDocumentsUseCase,
    DeleteEmbeddingUseCase
)
from ...domain.repositories import EmbeddingRepository, DocumentRepository

router = APIRouter(prefix="/embeddings", tags=["embeddings"])


@router.post("/", response_model=EmbeddingResponse, status_code=status.HTTP_201_CREATED)
async def create_embedding(
    embedding_data: EmbeddingCreate,
    embedding_repo: EmbeddingRepository = Depends(get_embedding_repository)
):
    """Create a new embedding for a document"""
    try:
        use_case = CreateEmbeddingUseCase(embedding_repo)
        embedding = await use_case.execute(
            document_id=embedding_data.document_id,
            vector=embedding_data.vector,
            model_name=embedding_data.model_name,
            dimension=embedding_data.dimension
        )
        return embedding
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/document/{document_id}", response_model=EmbeddingResponse)
async def get_document_embedding(
    document_id: int,
    embedding_repo: EmbeddingRepository = Depends(get_embedding_repository)
):
    """Get embedding for a specific document"""
    use_case = GetDocumentEmbeddingUseCase(embedding_repo)
    embedding = await use_case.execute(document_id)
    if not embedding:
        raise HTTPException(status_code=404, detail="Embedding not found for this document")
    return embedding


@router.post("/search/similar", response_model=List[DocumentResponse])
async def search_similar_documents(
    search_data: SimilaritySearch,
    embedding_repo: EmbeddingRepository = Depends(get_embedding_repository),
    document_repo: DocumentRepository = Depends(get_document_repository)
):
    """Search for similar documents using vector similarity"""
    try:
        use_case = SearchSimilarDocumentsUseCase(embedding_repo, document_repo)
        documents = await use_case.execute(search_data.vector, search_data.limit)
        return documents
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/document/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_embedding(
    document_id: int,
    embedding_repo: EmbeddingRepository = Depends(get_embedding_repository)
):
    """Delete embedding for a specific document"""
    try:
        use_case = DeleteEmbeddingUseCase(embedding_repo)
        success = await use_case.execute(document_id)
        if not success:
            raise HTTPException(status_code=404, detail="Embedding not found for this document")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
