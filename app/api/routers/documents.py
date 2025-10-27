from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List, Optional
from ..schemas import DocumentCreate, DocumentResponse, DocumentUpdate, SearchQuery
from ..dependencies import get_document_repository
from ...use_cases.document_use_cases import (
    CreateDocumentUseCase,
    GetDocumentUseCase,
    SearchDocumentsUseCase,
    UpdateDocumentUseCase,
    DeleteDocumentUseCase,
    GetUserDocumentsUseCase
)
from ...domain.repositories import DocumentRepository

router = APIRouter(prefix="/documents", tags=["documents"])


@router.post("/", response_model=DocumentResponse, status_code=status.HTTP_201_CREATED)
async def create_document(
    document_data: DocumentCreate,
    user_id: int = Query(..., description="User ID who owns the document"),
    document_repo: DocumentRepository = Depends(get_document_repository)
):
    """Create a new document"""
    try:
        use_case = CreateDocumentUseCase(document_repo)
        document = await use_case.execute(
            title=document_data.title,
            content=document_data.content,
            user_id=user_id,
            is_public=document_data.is_public,
            tags=document_data.tags
        )
        return document
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{document_id}", response_model=DocumentResponse)
async def get_document(
    document_id: int,
    document_repo: DocumentRepository = Depends(get_document_repository)
):
    """Get document by ID"""
    use_case = GetDocumentUseCase(document_repo)
    document = await use_case.execute(document_id)
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    return document


@router.put("/{document_id}", response_model=DocumentResponse)
async def update_document(
    document_id: int,
    document_data: DocumentUpdate,
    document_repo: DocumentRepository = Depends(get_document_repository)
):
    """Update document"""
    try:
        # Get existing document
        get_use_case = GetDocumentUseCase(document_repo)
        existing_document = await get_use_case.execute(document_id)
        if not existing_document:
            raise HTTPException(status_code=404, detail="Document not found")
        
        # Update document data
        update_data = document_data.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(existing_document, field, value)
        
        # Save updated document
        update_use_case = UpdateDocumentUseCase(document_repo)
        updated_document = await update_use_case.execute(existing_document)
        return updated_document
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_document(
    document_id: int,
    document_repo: DocumentRepository = Depends(get_document_repository)
):
    """Delete document"""
    try:
        use_case = DeleteDocumentUseCase(document_repo)
        success = await use_case.execute(document_id)
        if not success:
            raise HTTPException(status_code=404, detail="Document not found")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/", response_model=List[DocumentResponse])
async def list_user_documents(
    user_id: int = Query(..., description="User ID to get documents for"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    document_repo: DocumentRepository = Depends(get_document_repository)
):
    """List documents for a specific user"""
    use_case = GetUserDocumentsUseCase(document_repo)
    documents = await use_case.execute(user_id, skip, limit)
    return documents


@router.post("/search", response_model=List[DocumentResponse])
async def search_documents(
    search_query: SearchQuery,
    document_repo: DocumentRepository = Depends(get_document_repository)
):
    """Search documents by query"""
    use_case = SearchDocumentsUseCase(document_repo)
    documents = await use_case.execute(search_query.query, search_query.user_id)
    return documents
