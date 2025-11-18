from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uvicorn
import uuid
import traceback
import asyncio
from backend.rag_chain import RAGChain

app = FastAPI(
    title="AI Tutor RAG API",
    version="1.1.0",
    description="FastAPI backend for AI Tutor — ML & AI learning assistant"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
rag_chain = None 

@app.on_event("startup")
async def startup_event():
    """Load RAGChain once when the server starts."""
    global rag_chain
    print(" Initializing AI Tutor RAG backend...")

    try:
        loop = asyncio.get_event_loop()
        rag_chain = await loop.run_in_executor(None, RAGChain)
        print(" RAGChain initialized and ready!")
    except Exception as e:
        print(f" Failed to initialize RAGChain: {e}")
        rag_chain = None

class QueryRequest(BaseModel):
    query: str

class ChatRequest(BaseModel):
    query: str
    session_id: Optional[str] = None

class QueryResponse(BaseModel):
    text: str
    emotion: Optional[str] = "neutral"
    sources: Optional[list] = []

class ChatResponse(BaseModel):
    text: str
    emotion: Optional[str] = "neutral"
    sources: Optional[list] = []
    session_id: str

@app.get("/")
async def root():
    return {
        "message": " AI Tutor RAG API is running",
        "endpoints": {
            "/query": "POST - Answer a single question",
            "/chat": "POST - Multi-turn conversational chat",
            "/health": "GET - Health check"
        }
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "API is running"}

@app.post("/query", response_model=QueryResponse)
async def query_endpoint(request: QueryRequest):
    """Answer a single query without conversation context."""
    if not rag_chain:
        raise HTTPException(status_code=500, detail="RAGChain not initialized")

    try:
        print(f" Query received: {request.query}")
        result = rag_chain.answer_query(request.query)
        print(f" Query processed: {result.get('text', '')[:100]}...")

        return QueryResponse(
            text=result.get("text", "No response generated."),
            emotion=result.get("emotion", "neutral"),
            sources=result.get("sources", [])
        )
    except Exception as e:
        print(" Error inside /query:", str(e))
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """Maintain multi-turn chat session."""
    if not rag_chain:
        raise HTTPException(status_code=500, detail="RAGChain not initialized")

    try:
        session_id = request.session_id or str(uuid.uuid4())
        print(f" Chat request ({session_id}): {request.query}")

        result = rag_chain.answer_query(request.query)
        print(f" Chat response: {result.get('text', '')[:100]}...")

        return ChatResponse(
            text=result.get("text", "No response generated."),
            emotion=result.get("emotion", "neutral"),
            sources=result.get("sources", []),
            session_id=session_id
        )
    except Exception as e:
        print(" Error inside /chat:", str(e))
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    print(" Starting AI Tutor API Server...")
    print(" API running at: http://localhost:8000")
    print(" Docs: http://localhost:8000/docs")
    uvicorn.run(app, host="0.0.0.0", port=8000)
