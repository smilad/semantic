import numpy as np
from typing import List, Dict, Any
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from ...domain.services import SemanticSearchService
from ...domain.entities import Document, Embedding


class SentenceTransformerSemanticSearch(SemanticSearchService):
    def __init__(self, model_name: str = "paraphrase-multilingual-MiniLM-L12-v2"):
        """
        Initialize with a multilingual model that supports Persian text
        """
        self.model = SentenceTransformer(model_name)
        self.model_name = model_name

    async def generate_embedding(self, text: str) -> List[float]:
        """Generate embedding vector for given text"""
        try:
            # Clean and preprocess text
            cleaned_text = self._preprocess_text(text)
            
            # Generate embedding
            embedding = self.model.encode([cleaned_text])
            return embedding[0].tolist()
        except Exception as e:
            print(f"Error generating embedding: {e}")
            # Return zero vector as fallback
            return [0.0] * 384  # Default dimension

    async def search_similar(self, query: str, documents: List[Document], 
                           embeddings: List[Embedding], limit: int = 10) -> List[Dict[str, Any]]:
        """Search for similar documents based on semantic similarity"""
        try:
            # Generate query embedding
            query_embedding = await self.generate_embedding(query)
            query_vector = np.array(query_embedding).reshape(1, -1)
            
            results = []
            
            # Calculate similarity for each document
            for i, (document, embedding) in enumerate(zip(documents, embeddings)):
                if embedding and embedding.vector:
                    # Convert embedding vector to numpy array
                    doc_vector = np.array(embedding.vector).reshape(1, -1)
                    
                    # Calculate cosine similarity
                    similarity = await self.calculate_similarity(query_embedding, embedding.vector)
                    
                    results.append({
                        "document": document,
                        "similarity": float(similarity),
                        "embedding": embedding
                    })
            
            # Sort by similarity (highest first)
            results.sort(key=lambda x: x["similarity"], reverse=True)
            
            # Return top results
            return results[:limit]
            
        except Exception as e:
            print(f"Error in semantic search: {e}")
            return []

    async def calculate_similarity(self, vector1: List[float], vector2: List[float]) -> float:
        """Calculate cosine similarity between two vectors"""
        try:
            # Convert to numpy arrays
            v1 = np.array(vector1).reshape(1, -1)
            v2 = np.array(vector2).reshape(1, -1)
            
            # Calculate cosine similarity
            similarity = cosine_similarity(v1, v2)[0][0]
            return float(similarity)
        except Exception as e:
            print(f"Error calculating similarity: {e}")
            return 0.0

    def _preprocess_text(self, text: str) -> str:
        """Preprocess text for better embedding generation"""
        if not text:
            return ""
        
        # Basic text cleaning
        cleaned = text.strip()
        
        # Remove extra whitespace
        cleaned = " ".join(cleaned.split())
        
        return cleaned
