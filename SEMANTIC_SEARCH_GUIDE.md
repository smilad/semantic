# 🧠 Semantic Search Guide

This guide explains how to use the **semantic search** functionality in your FastAPI application.

## 🎯 **What is Semantic Search?**

Semantic search understands the **meaning** of your query, not just exact word matches. For example:

- **Query**: "پیتزا خوشمزه" (delicious pizza)
- **Finds**: Documents about "پیتزا" (pizza) even though the exact words don't match
- **Why**: The AI understands that "خوشمزه" (delicious) relates to food and "پیتزا" (pizza)

## 🚀 **How It Works**

1. **Text Processing**: Your query is processed by a multilingual AI model
2. **Vector Generation**: The text is converted to a numerical vector (embedding)
3. **Similarity Search**: The system compares your query vector with stored document vectors
4. **Results**: Returns documents ranked by semantic similarity

## 📊 **Example Results**

### Test Data:
```
Document 1: "پیتزا یک غذای ایتالیایی خوشمزه است"
Document 2: "برگر یک غذای آمریکایی محبوب است"  
Document 3: "کباب یک غذای سنتی ایرانی است"
Document 4: "سوشی یک غذای ژاپنی است"
```

### Search Results:

**Query: "پیتزا خوشمزه"**
```
1. پیتزا (similarity: 0.890) ✅ Perfect match!
2. کباب (similarity: 0.433)   ✅ Related food
3. برگر (similarity: 0.325)   ✅ Related food
```

**Query: "غذای ایتالیایی"**
```
1. پیتزا (similarity: 0.734) ✅ Italian food
2. کباب (similarity: 0.518)   ✅ Food category
3. برگر (similarity: 0.362)   ✅ Food category
```

## 🔧 **API Endpoints**

### 1. **Semantic Search**
```bash
POST /api/v1/search/semantic
Content-Type: application/json

{
  "query": "پیتزا خوشمزه",
  "user_id": null
}
```

**Response:**
```json
[
  {
    "document": {
      "id": 1,
      "title": "پیتزا",
      "content": "پیتزا یک غذای ایتالیایی خوشمزه است...",
      "similarity": 0.890
    }
  }
]
```

### 2. **Create Document with Auto-Embedding**
```bash
POST /api/v1/search/create-with-embedding
?title=پیتزا
&content=پیتزا یک غذای ایتالیایی خوشمزه است
&user_id=1
&is_public=true
```

### 3. **Test Persian Text Processing**
```bash
GET /api/v1/search/test-persian
```

## 🛠️ **Usage Examples**

### Python Example:
```python
import requests

# Search for similar documents
response = requests.post(
    "http://localhost:8000/api/v1/search/semantic",
    json={"query": "پیتزا خوشمزه"}
)

results = response.json()
for result in results:
    print(f"Title: {result['document']['title']}")
    print(f"Similarity: {result['similarity']:.3f}")
    print(f"Content: {result['document']['content'][:50]}...")
```

### cURL Example:
```bash
# Search
curl -X POST "http://localhost:8000/api/v1/search/semantic" \
  -H "Content-Type: application/json" \
  -d '{"query": "پیتزا خوشمزه"}'

# Create document
curl -X POST "http://localhost:8000/api/v1/search/create-with-embedding" \
  -G \
  -d "title=پیتزا" \
  -d "content=پیتزا یک غذای ایتالیایی خوشمزه است" \
  -d "user_id=1"
```

## 🎯 **Your Use Case**

Based on your requirements:

### **Data Structure:**
```
Table: ventures
- id
- name (e.g., "پیتزا")
- venture (e.g., "food")
- vector (embedded representation of "پیتزا")
```

### **Search Flow:**
1. User searches: "پیتزا خوشمزه"
2. System generates embedding for the query
3. Compares with stored venture vectors
4. Returns most similar ventures ranked by similarity

### **Example Implementation:**
```python
# Your venture data
ventures = [
    {"name": "پیتزا", "venture": "food", "vector": [0.1, 0.2, ...]},
    {"name": "برگر", "venture": "food", "vector": [0.3, 0.1, ...]},
    {"name": "کباب", "venture": "food", "vector": [0.2, 0.4, ...]}
]

# User query
query = "پیتزا خوشمزه"

# Search results
results = semantic_search(query, ventures)
# Returns: [{"name": "پیتزا", "similarity": 0.890}, ...]
```

## 🔍 **Similarity Scores Explained**

- **0.8-1.0**: Very similar (exact or near-exact match)
- **0.6-0.8**: Similar (related content)
- **0.4-0.6**: Somewhat similar (loosely related)
- **0.2-0.4**: Barely similar (minimal relation)
- **0.0-0.2**: Not similar (unrelated)

## 🌟 **Benefits**

1. **Natural Language**: Users can search in their own words
2. **Multilingual**: Supports Persian, English, and other languages
3. **Context Aware**: Understands meaning, not just keywords
4. **Fuzzy Matching**: Finds results even with typos or variations
5. **Ranked Results**: Most relevant results first

## 🚀 **Getting Started**

1. **Start the server:**
   ```bash
   python run.py
   ```

2. **Test the API:**
   ```bash
   curl http://localhost:8000/api/v1/search/test-persian
   ```

3. **Create some data:**
   ```bash
   curl -X POST "http://localhost:8000/api/v1/search/create-with-embedding" \
     -G -d "title=پیتزا" -d "content=پیتزا خوشمزه" -d "user_id=1"
   ```

4. **Search:**
   ```bash
   curl -X POST "http://localhost:8000/api/v1/search/semantic" \
     -H "Content-Type: application/json" \
     -d '{"query": "پیتزا خوشمزه"}'
   ```

Your semantic search is now ready to handle natural language queries in Persian! 🎉
