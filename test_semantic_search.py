#!/usr/bin/env python3
"""
Test script for semantic search functionality
"""

import asyncio
import sys
import os

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.infrastructure.database import create_db_and_tables, get_db
from app.infrastructure.repositories import SQLModelUserRepository, SQLModelDocumentRepository, SQLModelEmbeddingRepository
from app.infrastructure.services import SentenceTransformerSemanticSearch
from app.use_cases.semantic_search_use_cases import SemanticSearchUseCase

async def test_semantic_search():
    """Test semantic search functionality with Persian text"""
    print("🧪 Testing Semantic Search with Persian Text...")
    
    # Create tables
    create_db_and_tables()
    print("✓ Database tables created")
    
    # Get database session
    db = next(get_db())
    
    try:
        # Initialize repositories
        user_repo = SQLModelUserRepository(db)
        document_repo = SQLModelDocumentRepository(db)
        embedding_repo = SQLModelEmbeddingRepository(db)
        
        # Initialize semantic search service
        semantic_service = SentenceTransformerSemanticSearch()
        
        # Initialize use case
        search_use_case = SemanticSearchUseCase(semantic_service, document_repo, embedding_repo)
        
        # Create a test user
        from app.domain.entities import User
        test_user = User(
            email="test@example.com",
            username="testuser",
            full_name="Test User"
        )
        created_user = await user_repo.create(test_user)
        print(f"✓ User created: {created_user.username} (ID: {created_user.id})")
        
        # Create test documents with Persian content
        test_documents = [
            {
                "title": "پیتزا",
                "content": "پیتزا یک غذای ایتالیایی خوشمزه است که با خمیر، سس گوجه فرنگی و پنیر درست می‌شود",
                "tags": "food, italian, pizza"
            },
            {
                "title": "برگر",
                "content": "برگر یک غذای آمریکایی محبوب است که با گوشت، نان و سبزیجات سرو می‌شود",
                "tags": "food, american, burger"
            },
            {
                "title": "کباب",
                "content": "کباب یک غذای سنتی ایرانی است که با گوشت و سبزیجات کباب می‌شود",
                "tags": "food, iranian, kebab"
            },
            {
                "title": "سوشی",
                "content": "سوشی یک غذای ژاپنی است که با برنج و ماهی خام درست می‌شود",
                "tags": "food, japanese, sushi"
            }
        ]
        
        print("\n📝 Creating test documents with embeddings...")
        created_documents = []
        for doc_data in test_documents:
            document = await search_use_case.create_document_with_embedding(
                title=doc_data["title"],
                content=doc_data["content"],
                user_id=created_user.id,
                is_public=True
            )
            created_documents.append(document)
            print(f"  ✓ Created: {document.title}")
        
        print(f"\n🔍 Testing semantic search...")
        
        # Test queries
        test_queries = [
            "پیتزا خوشمزه",
            "غذای ایتالیایی",
            "کباب ایرانی",
            "سوشی ژاپنی",
            "برگر آمریکایی"
        ]
        
        for query in test_queries:
            print(f"\n🔎 Query: '{query}'")
            results = await search_use_case.search_similar_documents(query, limit=3)
            
            if results:
                print("  Results:")
                for i, result in enumerate(results, 1):
                    similarity = result["similarity"]
                    doc = result["document"]
                    print(f"    {i}. {doc.title} (similarity: {similarity:.3f})")
                    print(f"       Content: {doc.content[:50]}...")
            else:
                print("  No results found")
        
        print("\n🎉 Semantic search test completed successfully!")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    asyncio.run(test_semantic_search())
