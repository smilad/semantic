from typing import List, Optional
from sqlmodel import Session, select, and_, or_
from ..domain.entities import User, Document, Embedding
from ..domain.repositories import UserRepository, DocumentRepository, EmbeddingRepository
from ..models import UserModel, DocumentModel, EmbeddingModel


class SQLModelUserRepository(UserRepository):
    def __init__(self, db: Session):
        self.db = db

    async def create(self, user: User) -> User:
        db_user = UserModel(
            email=user.email,
            username=user.username,
            full_name=user.full_name,
            is_active=user.is_active,
            is_verified=user.is_verified
        )
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        
        return User(
            id=db_user.id,
            email=db_user.email,
            username=db_user.username,
            full_name=db_user.full_name,
            is_active=db_user.is_active,
            is_verified=db_user.is_verified,
            created_at=db_user.created_at,
            updated_at=db_user.updated_at
        )

    async def get_by_id(self, user_id: int) -> Optional[User]:
        statement = select(UserModel).where(UserModel.id == user_id)
        db_user = self.db.exec(statement).first()
        if db_user:
            return User(
                id=db_user.id,
                email=db_user.email,
                username=db_user.username,
                full_name=db_user.full_name,
                is_active=db_user.is_active,
                is_verified=db_user.is_verified,
                created_at=db_user.created_at,
                updated_at=db_user.updated_at
            )
        return None

    async def get_by_email(self, email: str) -> Optional[User]:
        statement = select(UserModel).where(UserModel.email == email)
        db_user = self.db.exec(statement).first()
        if db_user:
            return User(
                id=db_user.id,
                email=db_user.email,
                username=db_user.username,
                full_name=db_user.full_name,
                is_active=db_user.is_active,
                is_verified=db_user.is_verified,
                created_at=db_user.created_at,
                updated_at=db_user.updated_at
            )
        return None

    async def get_by_username(self, username: str) -> Optional[User]:
        statement = select(UserModel).where(UserModel.username == username)
        db_user = self.db.exec(statement).first()
        if db_user:
            return User(
                id=db_user.id,
                email=db_user.email,
                username=db_user.username,
                full_name=db_user.full_name,
                is_active=db_user.is_active,
                is_verified=db_user.is_verified,
                created_at=db_user.created_at,
                updated_at=db_user.updated_at
            )
        return None

    async def update(self, user: User) -> User:
        statement = select(UserModel).where(UserModel.id == user.id)
        db_user = self.db.exec(statement).first()
        if db_user:
            db_user.email = user.email
            db_user.username = user.username
            db_user.full_name = user.full_name
            db_user.is_active = user.is_active
            db_user.is_verified = user.is_verified
            self.db.add(db_user)
            self.db.commit()
            self.db.refresh(db_user)
            
            return User(
                id=db_user.id,
                email=db_user.email,
                username=db_user.username,
                full_name=db_user.full_name,
                is_active=db_user.is_active,
                is_verified=db_user.is_verified,
                created_at=db_user.created_at,
                updated_at=db_user.updated_at
            )
        return user

    async def delete(self, user_id: int) -> bool:
        statement = select(UserModel).where(UserModel.id == user_id)
        db_user = self.db.exec(statement).first()
        if db_user:
            self.db.delete(db_user)
            self.db.commit()
            return True
        return False

    async def list(self, skip: int = 0, limit: int = 100) -> List[User]:
        statement = select(UserModel).offset(skip).limit(limit)
        db_users = self.db.exec(statement).all()
        users = []
        for user in db_users:
            users.append(User(
                id=user.id,
                email=user.email,
                username=user.username,
                full_name=user.full_name,
                is_active=user.is_active,
                is_verified=user.is_verified,
                created_at=user.created_at,
                updated_at=user.updated_at
            ))
        return users


class SQLModelDocumentRepository(DocumentRepository):
    def __init__(self, db: Session):
        self.db = db

    async def create(self, document: Document) -> Document:
        db_document = DocumentModel(
            title=document.title,
            content=document.content,
            user_id=document.user_id,
            is_public=document.is_public,
            tags=document.tags
        )
        self.db.add(db_document)
        self.db.commit()
        self.db.refresh(db_document)
        
        return Document(
            id=db_document.id,
            title=db_document.title,
            content=db_document.content,
            user_id=db_document.user_id,
            is_public=db_document.is_public,
            tags=db_document.tags,
            created_at=db_document.created_at,
            updated_at=db_document.updated_at
        )

    async def get_by_id(self, document_id: int) -> Optional[Document]:
        statement = select(DocumentModel).where(DocumentModel.id == document_id)
        db_document = self.db.exec(statement).first()
        if db_document:
            return Document(
                id=db_document.id,
                title=db_document.title,
                content=db_document.content,
                user_id=db_document.user_id,
                is_public=db_document.is_public,
                tags=db_document.tags,
                created_at=db_document.created_at,
                updated_at=db_document.updated_at
            )
        return None

    async def get_by_user_id(self, user_id: int, skip: int = 0, limit: int = 100) -> List[Document]:
        statement = select(DocumentModel).where(DocumentModel.user_id == user_id).offset(skip).limit(limit)
        db_documents = self.db.exec(statement).all()
        documents = []
        for doc in db_documents:
            documents.append(Document(
                id=doc.id,
                title=doc.title,
                content=doc.content,
                user_id=doc.user_id,
                is_public=doc.is_public,
                tags=doc.tags,
                created_at=doc.created_at,
                updated_at=doc.updated_at
            ))
        return documents

    async def search(self, query: str, user_id: Optional[int] = None) -> List[Document]:
        search_filter = or_(
            DocumentModel.title.contains(query),
            DocumentModel.content.contains(query),
            DocumentModel.tags.contains(query)
        )
        
        if user_id:
            search_filter = and_(search_filter, DocumentModel.user_id == user_id)
        
        statement = select(DocumentModel).where(search_filter)
        db_documents = self.db.exec(statement).all()
        documents = []
        for doc in db_documents:
            documents.append(Document(
                id=doc.id,
                title=doc.title,
                content=doc.content,
                user_id=doc.user_id,
                is_public=doc.is_public,
                tags=doc.tags,
                created_at=doc.created_at,
                updated_at=doc.updated_at
            ))
        return documents

    async def update(self, document: Document) -> Document:
        statement = select(DocumentModel).where(DocumentModel.id == document.id)
        db_document = self.db.exec(statement).first()
        if db_document:
            db_document.title = document.title
            db_document.content = document.content
            db_document.is_public = document.is_public
            db_document.tags = document.tags
            self.db.add(db_document)
            self.db.commit()
            self.db.refresh(db_document)
            
            return Document(
                id=db_document.id,
                title=db_document.title,
                content=db_document.content,
                user_id=db_document.user_id,
                is_public=db_document.is_public,
                tags=db_document.tags,
                created_at=db_document.created_at,
                updated_at=db_document.updated_at
            )
        return document

    async def delete(self, document_id: int) -> bool:
        statement = select(DocumentModel).where(DocumentModel.id == document_id)
        db_document = self.db.exec(statement).first()
        if db_document:
            self.db.delete(db_document)
            self.db.commit()
            return True
        return False

    async def list_all(self, skip: int = 0, limit: int = 1000) -> List[Document]:
        statement = select(DocumentModel).offset(skip).limit(limit)
        db_documents = self.db.exec(statement).all()
        documents = []
        for doc in db_documents:
            documents.append(Document(
                id=doc.id,
                title=doc.title,
                content=doc.content,
                user_id=doc.user_id,
                is_public=doc.is_public,
                tags=doc.tags,
                created_at=doc.created_at,
                updated_at=doc.updated_at
            ))
        return documents


class SQLModelEmbeddingRepository(EmbeddingRepository):
    def __init__(self, db: Session):
        self.db = db

    async def create(self, embedding: Embedding) -> Embedding:
        db_embedding = EmbeddingModel(
            document_id=embedding.document_id,
            model_name=embedding.model_name,
            dimension=embedding.dimension
        )
        db_embedding.set_vector(embedding.vector)
        self.db.add(db_embedding)
        self.db.commit()
        self.db.refresh(db_embedding)
        
        return Embedding(
            id=db_embedding.id,
            document_id=db_embedding.document_id,
            vector=db_embedding.get_vector(),
            model_name=db_embedding.model_name,
            dimension=db_embedding.dimension,
            created_at=db_embedding.created_at,
            updated_at=db_embedding.updated_at
        )

    async def get_by_document_id(self, document_id: int) -> Optional[Embedding]:
        statement = select(EmbeddingModel).where(EmbeddingModel.document_id == document_id)
        db_embedding = self.db.exec(statement).first()
        if db_embedding:
            return Embedding(
                id=db_embedding.id,
                document_id=db_embedding.document_id,
                vector=db_embedding.get_vector(),
                model_name=db_embedding.model_name,
                dimension=db_embedding.dimension,
                created_at=db_embedding.created_at,
                updated_at=db_embedding.updated_at
            )
        return None

    async def search_similar(self, vector: List[float], limit: int = 10) -> List[Embedding]:
        # This is a simplified implementation. In production, you'd use vector similarity search
        # with libraries like pgvector, faiss, or similar
        statement = select(EmbeddingModel).limit(limit)
        db_embeddings = self.db.exec(statement).all()
        embeddings = []
        for emb in db_embeddings:
            embeddings.append(Embedding(
                id=emb.id,
                document_id=emb.document_id,
                vector=emb.get_vector(),
                model_name=emb.model_name,
                dimension=emb.dimension,
                created_at=emb.created_at,
                updated_at=emb.updated_at
            ))
        return embeddings

    async def delete_by_document_id(self, document_id: int) -> bool:
        statement = select(EmbeddingModel).where(EmbeddingModel.document_id == document_id)
        db_embedding = self.db.exec(statement).first()
        if db_embedding:
            self.db.delete(db_embedding)
            self.db.commit()
            return True
        return False