# 🏗️ AI Tutor System Architecture

## Overview

The AI Tutor is a conversational learning assistant built with a modular architecture consisting of:
- **Backend**: RAG pipeline with FastAPI
- **Frontend**: Streamlit-based UI with animated mascot
- **Speech Processing**: STT and TTS modules
- **Knowledge Base**: Vector database with educational content

## System Flow Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                              │
│                      (Streamlit Frontend)                           │
│                                                                     │
│  ┌─────────────┐                            ┌──────────────┐      │
│  │   Text      │                            │    Voice     │      │
│  │   Input     │                            │    Input     │      │
│  └──────┬──────┘                            └──────┬───────┘      │
│         │                                           │              │
│         │                      ┌────────────────────┘              │
│         │                      │                                   │
│         └──────────────────────┼───────────────┐                  │
│                                ▼               │                  │
│                         ┌────────────┐         │                  │
│                         │ STT Module │         │                  │
│                         │  (Google)  │         │                  │
│                         └──────┬─────┘         │                  │
│                                │               │                  │
│                                └───────────────┤                  │
│                                                ▼                  │
└────────────────────────────────────────────────┼──────────────────┘
                                                 │
                                                 │ HTTP POST
                                                 │
┌────────────────────────────────────────────────┼──────────────────┐
│                          BACKEND API                               │
│                        (FastAPI Server)                            │
│                                                ▼                   │
│                          ┌──────────────────────────┐             │
│                          │   /chat or /query        │             │
│                          │    API Endpoint          │             │
│                          └──────────┬───────────────┘             │
│                                     │                              │
│                                     ▼                              │
│  ┌──────────────────────────────────────────────────────────┐    │
│  │              RAG PIPELINE (LangChain)                    │    │
│  │                                                           │    │
│  │  1. Query Understanding                                  │    │
│  │     ↓                                                     │    │
│  │  2. Vector Retrieval (ChromaDB)                          │    │
│  │     │                                                     │    │
│  │     │  ┌─────────────────────────────┐                  │    │
│  │     └─→│  Sentence Transformers      │                  │    │
│  │        │  Embeddings (all-MiniLM)    │                  │    │
│  │        └─────────────┬───────────────┘                  │    │
│  │                      ▼                                   │    │
│  │        ┌─────────────────────────────┐                  │    │
│  │        │   ChromaDB Vector Store     │                  │    │
│  │        │  (Educational Documents)    │                  │    │
│  │        └─────────────┬───────────────┘                  │    │
│  │                      │                                   │    │
│  │                      ▼ (Relevant Context)               │    │
│  │  3. Prompt Construction                                  │    │
│  │     ↓                                                     │    │
│  │  4. LLM Generation                                       │    │
│  │     │                                                     │    │
│  │     │  ┌─────────────────────────────┐                  │    │
│  │     └─→│  Hugging Face API           │                  │    │
│  │        │  (Mistral-7B-Instruct)      │                  │    │
│  │        └─────────────┬───────────────┘                  │    │
│  │                      ▼                                   │    │
│  │  5. Emotion Detection                                    │    │
│  │     ↓                                                     │    │
│  │  6. Response Formatting                                  │    │
│  │                                                           │    │
│  └──────────────────────────┬────────────────────────────────┘    │
│                             │                                     │
│                             ▼                                     │
│              ┌──────────────────────────────┐                    │
│              │  Response JSON                │                    │
│              │  {                            │                    │
│              │    "text": "...",             │                    │
│              │    "emotion": "explaining",   │                    │
│              │    "sources": [...]           │                    │
│              │  }                            │                    │
│              └──────────────┬────────────────┘                    │
│                             │                                     │
└─────────────────────────────┼─────────────────────────────────────┘
                              │ HTTP Response
                              │
┌─────────────────────────────┼─────────────────────────────────────┐
│                       FRONTEND PROCESSING                         │
│                             ▼                                     │
│              ┌──────────────────────────────┐                    │
│              │  Update Chat History         │                    │
│              └──────────────┬────────────────┘                    │
│                             │                                     │
│                             ▼                                     │
│              ┌──────────────────────────────┐                    │
│              │  Update Mascot Emotion       │                    │
│              │  (😊 🤔 👨‍🏫 😐)                │                    │
│              └──────────────┬────────────────┘                    │
│                             │                                     │
│                             ▼                                     │
│              ┌──────────────────────────────┐                    │
│              │  Generate TTS Audio          │                    │
│              │  (gTTS)                      │                    │
│              └──────────────┬────────────────┘                    │
│                             │                                     │
│                             ▼                                     │
│              ┌──────────────────────────────┐                    │
│              │  Play Audio Response         │                    │
│              │  Display Text                │                    │
│              └──────────────────────────────┘                    │
│                                                                   │
└───────────────────────────────────────────────────────────────────┘
```

## Component Details

### 1. Frontend (Streamlit)
- **File**: `app.py`
- **Purpose**: User interface with mascot and input controls
- **Features**:
  - Text input field
  - Voice recording button
  - Animated mascot with emotion states
  - Chat history display
  - Audio playback
- **Technologies**: Streamlit, streamlit-webrtc

### 2. Speech-to-Text (STT)
- **File**: `utils/speech_to_text.py`
- **Purpose**: Convert voice input to text
- **Service**: Google Speech Recognition (free)
- **Features**:
  - Microphone recording
  - Audio file transcription
  - Ambient noise adjustment
- **Library**: SpeechRecognition

### 3. Text-to-Speech (TTS)
- **File**: `utils/text_to_speech.py`
- **Purpose**: Convert AI responses to audio
- **Service**: Google Text-to-Speech (gTTS)
- **Features**:
  - Text to MP3 conversion
  - Adjustable speech speed
  - Multiple language support
- **Library**: gTTS

### 4. Backend API
- **File**: `backend/api.py`
- **Purpose**: RESTful API server
- **Framework**: FastAPI
- **Endpoints**:
  - `GET /` - API info
  - `GET /health` - Health check
  - `POST /query` - Single query (stateless)
  - `POST /chat` - Multi-turn conversation (stateful)
- **Features**:
  - CORS enabled
  - Request validation
  - Error handling

### 5. RAG Pipeline
- **File**: `backend/rag_chain.py`
- **Purpose**: Retrieve relevant context and generate responses
- **Components**:
  - **Document Retrieval**: ChromaDB vector search
  - **LLM Integration**: Hugging Face Inference API
  - **Emotion Detection**: Rule-based keyword analysis
  - **Conversation Memory**: Session-based history tracking

**RAG Flow**:
1. Receive user query
2. Generate query embedding
3. Search vector database for relevant chunks (top-k=3)
4. Construct prompt with context + query
5. Call Hugging Face LLM
6. Detect emotion from query/response
7. Return formatted response

### 6. Vector Database
- **File**: `backend/vector_db.py`
- **Purpose**: Store and retrieve educational content
- **Database**: ChromaDB (local, persistent)
- **Embeddings**: sentence-transformers/all-MiniLM-L6-v2
- **Documents**:
  - Machine Learning basics
  - Deep Learning concepts
  - Python ML libraries
- **Process**:
  1. Load text documents
  2. Split into 500-char chunks (50 overlap)
  3. Generate embeddings
  4. Store in ChromaDB with metadata

### 7. Educational Content
- **Location**: `data/` folder
- **Files**:
  - `ml_basics.txt` - ML fundamentals
  - `deep_learning.txt` - Neural networks, architectures
  - `python_ml_libraries.txt` - NumPy, Pandas, Scikit-learn, etc.
- **Format**: Plain text, structured sections

## Data Flow

### Text Input Flow
```
User types question
  → Frontend sends to /chat API
    → RAG retrieves context from ChromaDB
      → LLM generates response via Hugging Face
        → Emotion detected
          → Response returned to frontend
            → TTS generates audio
              → Mascot updates emotion
                → User sees/hears response
```

### Voice Input Flow
```
User clicks record button
  → Frontend records 5 seconds of audio
    → STT transcribes audio to text
      → [Same as text input flow from here]
```

## Technology Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Frontend | Streamlit | UI framework |
| API | FastAPI | REST API server |
| LLM | Hugging Face (Mistral-7B) | Text generation |
| RAG Framework | LangChain | Orchestration |
| Vector DB | ChromaDB | Document storage/retrieval |
| Embeddings | sentence-transformers | Text embeddings |
| STT | Google Speech API | Voice recognition |
| TTS | gTTS | Speech synthesis |
| Language | Python 3.12 | Core implementation |

## Security Considerations

1. **API Key Management**: Stored in `.env` file (not in version control)
2. **CORS**: Configured for local development
3. **Input Validation**: Pydantic models validate API requests
4. **Error Handling**: Proper exception handling throughout

## Scalability Considerations

### Current Setup (Single User)
- Local ChromaDB
- In-memory conversation storage
- Single-process FastAPI

### Production Improvements
- Deploy ChromaDB to cloud (Pinecone, Weaviate)
- Redis for conversation storage
- Multiple API workers (Gunicorn/Uvicorn)
- API gateway for load balancing
- Caching layer for frequent queries

## Performance Metrics

- **Vector Search**: ~100ms (local ChromaDB)
- **LLM Generation**: 3-10 seconds (Hugging Face API)
- **STT Transcription**: 1-2 seconds
- **TTS Generation**: 1-3 seconds
- **Total Response Time**: 5-15 seconds

## Error Handling

1. **API Errors**: Try-except blocks with user-friendly messages
2. **Network Issues**: Timeout handling (30s)
3. **STT Failures**: Fallback messages
4. **Vector DB**: Graceful initialization

## Future Enhancements

1. **Streaming Responses**: Real-time token generation
2. **Advanced Animations**: Lottie/Three.js mascot
3. **Multi-modal**: Image/diagram support
4. **Personalization**: User profiles and learning paths
5. **Analytics**: Usage tracking and insights

## Deployment Architecture

```
┌─────────────────┐
│   Load Balancer │
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
┌───▼──┐  ┌──▼───┐
│ API  │  │ API  │  (Multiple instances)
│ Pod  │  │ Pod  │
└───┬──┘  └──┬───┘
    │        │
    └────┬───┘
         │
    ┌────▼─────────┐
    │  Vector DB   │  (Managed service)
    │  (Cloud)     │
    └──────────────┘
```

## Monitoring & Logging

- API request/response logging
- Error tracking
- Performance metrics
- User interaction analytics

---

**Note**: This architecture is designed for the assessment. For production use, additional considerations for security, scalability, and monitoring would be required.
