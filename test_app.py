#!/usr/bin/env python3
"""
Simple test script to verify the application works
"""

import asyncio
import sys
import os

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.infrastructure.database import create_db_and_tables, get_db
from app.infrastructure.repositories import SQLModelUserRepository, SQLModelDocumentRepository
from app.use_cases.user_use_cases import CreateUserUseCase, GetUserUseCase
from app.use_cases.document_use_cases import CreateDocumentUseCase, GetDocumentUseCase

async def test_application():
    """Test basic functionality of the application"""
    print("Testing Embeder API...")
    
    # Create tables
    create_db_and_tables()
    print("✓ Database tables created")
    
    # Get database session
    db = next(get_db())
    
    try:
        # Test user creation
        user_repo = SQLModelUserRepository(db)
        create_user_use_case = CreateUserUseCase(user_repo)
        
        user = await create_user_use_case.execute(
            email="test@example.com",
            username="testuser",
            full_name="Test User"
        )
        print(f"✓ User created: {user.username} (ID: {user.id})")
        
        # Test user retrieval
        get_user_use_case = GetUserUseCase(user_repo)
        retrieved_user = await get_user_use_case.execute(user.id)
        print(f"✓ User retrieved: {retrieved_user.username}")
        
        # Test document creation
        document_repo = SQLModelDocumentRepository(db)
        create_document_use_case = CreateDocumentUseCase(document_repo)
        
        document = await create_document_use_case.execute(
            title="Test Document",
            content="This is a test document content",
            user_id=user.id,
            is_public=True,
            tags="test,example"
        )
        print(f"✓ Document created: {document.title} (ID: {document.id})")
        
        # Test document retrieval
        get_document_use_case = GetDocumentUseCase(document_repo)
        retrieved_document = await get_document_use_case.execute(document.id)
        print(f"✓ Document retrieved: {retrieved_document.title}")
        
        print("\n🎉 All tests passed! The application is working correctly.")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    asyncio.run(test_application())
