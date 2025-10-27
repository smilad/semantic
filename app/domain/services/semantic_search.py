from abc import ABC, abstractmethod
from typing import List, Dict, Any
from ..entities import Document, Embedding


class SemanticSearchService(ABC):
    @abstractmethod
    async def generate_embedding(self, text: str) -> List[float]:
        """Generate embedding vector for given text"""
        pass

    @abstractmethod
    async def search_similar(self, query: str, documents: List[Document], 
                           embeddings: List[Embedding], limit: int = 10) -> List[Dict[str, Any]]:
        """Search for similar documents based on semantic similarity"""
        pass

    @abstractmethod
    async def calculate_similarity(self, vector1: List[float], vector2: List[float]) -> float:
        """Calculate cosine similarity between two vectors"""
        pass
