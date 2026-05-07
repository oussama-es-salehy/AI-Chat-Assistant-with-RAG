# 🤖 AI Chat Assistant with RAG

<div align="center">

![AI Chat](https://img.shields.io/badge/AI-Chat%20Assistant-orange?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.13-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0-black?style=for-the-badge&logo=flask)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o-green?style=for-the-badge&logo=openai)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Local-blueviolet?style=for-the-badge)

**An intelligent conversational AI powered by Retrieval-Augmented Generation (RAG)**

*Ask questions, get accurate answers backed by your documents*

[Features](#-features) • [Quick Start](#-quick-start) • [Configuration](#-configuration) • [API](#-api-reference)

</div>

---

## 📋 Overview

AI Chat Assistant is a production-ready chatbot application that combines the power of OpenAI's GPT models with a local ChromaDB vector database-backed RAG system. It extracts information from PDF documents using advanced OCR, stores them as embeddings locally, and retrieves relevant context to provide accurate, contextual responses.

### ✨ Key Features

- 🧠 **Intelligent Conversations** - Context-aware responses using GPT-4o
- 📚 **Document Understanding** - Extracts and processes PDF documents using GPT-4o Vision OCR and PyMuPDF
- 🔍 **Semantic Search** - Vector similarity search using local ChromaDB for fast context retrieval
- 💾 **Persistent Memory** - Conversation history maintained across interactions
- 🎨 **Beautiful UI & CLI** - Modern web interface plus a built-in terminal chat (`terminal_chat.py`)
- ⚡ **Fast & Efficient** - Optimized chunk sizes and local embeddings without complex database setups
- 🔒 **Secure** - Environment-based configuration and local vector storage

---

## 🏗️ Architecture

```
┌─────────────┐      ┌─────────────┐
│ Web UI (JS) │      │  Terminal   │
└──────┬──────┘      └──────┬──────┘
       │                    │
       ▼                    ▼
┌───────────────────────────────┐
│        Flask API / App        │◄────►┌──────────────┐
└──────┬────────────────────────┘      │   OpenAI     │
       │                               │   GPT-4o     │
       ▼                               └──────────────┘
┌─────────────┐      
│   Embeddings│      
│   Service   │      
└──────┬──────┘      
       │
       ▼
┌─────────────┐
│  ChromaDB   │
│   (Local)   │
└─────────────┘
```

---

## 🛠️ Tech Stack

### Backend
- **Flask** - Lightweight web framework
- **OpenAI API** - GPT-4o for chat completions and OCR (via GitHub Models endpoint)
- **ChromaDB** - Local vector database for embedding storage
- **LangChain** - Document processing and text splitting

### Frontend
- **HTML5 / JavaScript** - Modern vanilla JS
- **Tailwind CSS** - Utility-first styling
- **Terminal Interface** - Rich text console application (`terminal_chat.py`)

### Document Processing
- **PyMuPDF (fitz)** - Native, dependency-free PDF parsing
- **OpenCV & PIL** - Image preprocessing for OCR
- **RecursiveCharacterTextSplitter** - Smart text chunking

---

## 🚀 Quick Start

### Prerequisites

- Python 3.13+
- OpenAI API key (or GitHub Models token)

### Installation

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd full-agents-rag
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**

Create a `.env` file in the project root:

```env
# OpenAI Configuration (Using Azure/GitHub Models endpoint)
OPENAI_API_KEY=your_github_or_openai_token_here
```

5. **Process your documents**

Place your PDF files in the `services/` directory and run:

```bash
python services/rag_creation.py
```

This will:
- Extract text from PDFs using PyMuPDF and GPT-4o OCR
- Split text into optimized chunks
- Generate embeddings using OpenAI (`text-embedding-3-small`)
- Store everything locally in the `chroma_db` directory

6. **Start the Chat Interfaces**

**Option A: Web Interface**
```bash
python server.py
```
Then navigate to `http://localhost:8080` in your browser.

**Option B: Terminal Interface**
```bash
python terminal_chat.py
```

---

## 📁 Project Structure

```
full-agents-rag/
├── agents/                      # AI agent logic
│   ├── __init__.py
│   ├── index.py                 # Main conversation agent
│   ├── prompt.py                # System prompts
│   └── embeddings.py            # Embedding retrieval
├── chroma_db/                   # Local vector database storage
├── controllers/                 # Request handlers
│   └── agents.py
├── routes/                      # API routes
│   └── agents.py
├── services/                    # Core services
│   ├── chunks.py                # PDF processing & chunking
│   └── rag_creation.py          # Embedding generation & storage
├── views/                       # Frontend
│   └── index.html               # Chat interface
├── server.py                    # Flask application
├── terminal_chat.py             # CLI Chat Interface
├── requirements.txt             # Python dependencies
├── .env                         # Environment variables (create this)
└── README.md                    # You are here!
```

---

## ⚙️ Configuration

### Chunk Size Optimization

The default configuration uses:
- **Chunk size**: 300 characters
- **Chunk overlap**: 50 characters

Adjust in `services/chunks.py`:
```python
splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,      # Increase for longer context
    chunk_overlap=50,    # Increase for more context continuity
)
```

### AI Models

Default Embedding: `text-embedding-3-small` (Configured in `services/rag_creation.py` and `agents/embeddings.py`)
Default Chat & OCR: `gpt-4o` (Configured in `agents/index.py` and `services/chunks.py`)

---

## 🔌 API Reference

### POST `/api/agents/conversation`

Send a message to the AI assistant.

**Request:**
```json
{
  "query": "What is artificial intelligence?"
}
```

**Response:**
```json
{
  "response": "Artificial intelligence (AI) is...",
  "status": "success",
  "code": 200
}
```

---

## 🎨 UI Features

### Web Interface
- **Color Scheme**: Black and Stone (inspired by shadcn/ui)
- **Responsive**: Works on desktop, tablet, and mobile
- Real-time typing indicators, auto-scrolling, and smooth animations

### Terminal Interface
- Rich text formatting and markdown support
- Clean command-line layout with history

---

## 📊 How RAG Works

1. **Document Ingestion**
   - PDFs are loaded via PyMuPDF.
   - Pages are converted to optimized images and passed to GPT-4o Vision for highly accurate OCR.
   - Extracted text is split into semantic chunks.

2. **Embedding Generation**
   - Each chunk is embedded using OpenAI's embedding model.
   - Embeddings (vectors) are stored locally in ChromaDB.

3. **Query Processing**
   - User query is embedded using the same model.
   - Local vector similarity search via ChromaDB finds top relevant chunks.
   - Retrieved context is added to the conversation.

4. **Response Generation**
   - GPT model receives: system prompt + conversation history + retrieved context.
   - Generates contextually accurate response and maintains chat state.

---

## 🔧 Troubleshooting

### Common Issues

**1. "sqlite3.OperationalError" with ChromaDB**
- Solution: Ensure you have write permissions to the project directory, as ChromaDB creates local SQLite files in the `chroma_db` folder.

**2. "API key not found" or Unauthorized Error**
- Solution: Ensure your `.env` file contains a valid `OPENAI_API_KEY`. If using GitHub Models, make sure it's a valid GitHub token.

**3. "ModuleNotFoundError: No module named 'fitz'"**
- Solution: Ensure you've installed all requirements using `pip install -r requirements.txt`. `fitz` is provided by `PyMuPDF`.
