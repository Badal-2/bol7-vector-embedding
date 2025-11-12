# 🚀 BOL7 Technologies AI Assistant - RAG System

A production-ready **Retrieval Augmented Generation (RAG)** system built with Django, PostgreSQL, pgvector, and Google Gemini AI. This system enables semantic search over company documents and generates natural language responses using vector embeddings and large language models.


## 🎯 Project Overview

This AI-powered assistant allows users to ask questions about BOL7 Technologies and receive accurate, context-aware responses by:
1. Converting queries to vector embeddings
2. Searching a PostgreSQL database using semantic similarity (HNSW algorithm)
3. Retrieving the most relevant documents
4. Generating natural language responses using Google Gemini LLM



## ✨ Features

- **Vector Embeddings**: Text converted to 768-dimensional vectors using Google Gemini
- **Semantic Search**: Find relevant information based on meaning
- **HNSW Indexing**: 
- **Multilingual Support**:
- **RAG Architecture**: 
- **Docker Support**: PostgreSQL + pgvector running in containers
- **Clean UI**: Simple, functional interface for querying



## 🛠️ Tech Stack

- **Backend**: Django 5.x, Python 3.x
- **Database**: PostgreSQL 17 + pgvector extension
- **AI/ML**: Google Gemini API (Embeddings + LLM)
- **Vector Search**: HNSW algorithm, Cosine similarity
- **Infrastructure**: Docker, Docker Compose
- **Frontend**: HTML5, JavaScript (Vanilla)


## 📋 Prerequisites

- Python 3.8+
- Docker Desktop
- Google Gemini API Key (free tier available)
- Git



### System Architecture
```
User Query → Gemini Embedding → Vector Search (HNSW) 
→ Top-K Retrieval → Context + Query → Gemini LLM 
→ Natural Language Response
```

### Detailed Flow

1. **Data Ingestion** (Admin)
   - Company information stored in database
   - Text converted to 768-dim vectors
   - Saved with metadata (language, timestamp)

2. **User Query**
   - User asks question (e.g., "Where is BOL7 located?")
   - Query converted to vector using Gemini
   - Language automatically detected

3. **Vector Search**
   - HNSW algorithm finds similar vectors
   - Cosine similarity calculated
   - Top-2 most relevant documents retrieved

4. **RAG Generation**
   - Retrieved context + user query sent to LLM
   - Gemini generates natural language response
   - Response returned to user

5. **Output Display**
   - AI-generated answer
   - Query details (text, language, vector)
   - Retrieved context with similarity scores


## 📝 Example Usage

**Query:** "Who are the founders of BOL7?"

**AI Response:** "BOL7 Technologies was founded by Hemant Gupta and Pramod Saggar in September 2010."

**Retrieved Context:**
- Match 1: "BOL7 founders are Hemant Gupta and Pramod Saggar" (95% similarity)
- Match 2: "BOL7 was founded on September 29, 2010" (87% similarity)

## 🔑 Key Components

### Vector Embeddings
- Model: `text-embedding-004` (Google Gemini)
- Dimensions: 768
- Speed: ~400-500ms per embedding

### Search Algorithm
- **HNSW**: Hierarchical Navigable Small World graphs
- **Similarity**: Cosine similarity
- **Threshold**: 30% minimum match

### LLM
- Model: `gemini-2.0-flash`
- Task: Context-aware response generation
- Approach: RAG (Retrieval Augmented Generation)


## 🎓 Learning Resources

- [pgvector Documentation](https://github.com/pgvector/pgvector)
- [Google Gemini API](https://ai.google.dev/)
- [RAG Systems Explained](https://www.promptingguide.ai/research/rag)
- [HNSW Algorithm](https://arxiv.org/abs/1603.09320)

## 👨‍💻 Author

**Badal Chauhan**
- Python & AI Developer
- GitHub: [https://github.com/Badal-2)



<img width="1919" height="1079" alt="image" src="https://github.com/user-attachments/assets/adf04917-084e-44a2-877b-12d5c1baee55" />
<img width="1919" height="1077" alt="image" src="https://github.com/user-attachments/assets/48bfbf6f-2ff2-409c-81c6-7604ad245408" />




