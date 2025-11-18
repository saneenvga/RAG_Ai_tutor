# 🤖 AI Tutor - Conversational ML & AI Learning Assistant

A conversational AI tutor powered by RAG (Retrieval-Augmented Generation) that helps students learn Machine Learning and Artificial Intelligence concepts through voice and text interactions.

## 🎯 Features

- **RAG-powered Backend**: Uses LangChain + ChromaDB for knowledge retrieval
- **Voice Interaction**: Speech-to-Text (STT) and Text-to-Speech (TTS) capabilities
- **Animated Mascot**: Emotion-based visual feedback (happy, thinking, explaining, neutral)
- **Multi-turn Conversations**: Maintains conversation context across sessions
- **Live API Integration**: FastAPI backend with REST endpoints
- **Educational Content**: Pre-loaded with ML, Deep Learning, and Python ML library knowledge

## 🏗️ Architecture

```
User Input (Voice/Text)
    ↓
Speech-to-Text (Google Speech Recognition)
    ↓
FastAPI Backend
    ↓
RAG Pipeline (LangChain + ChromaDB)
    ↓
Hugging Face LLM (Mistral-7B)
    ↓
Response + Emotion Detection
    ↓
Text-to-Speech (gTTS)
    ↓
Streamlit Frontend with Animated Mascot
```

## 📋 Prerequisites

- Python 3.12.4 or higher
- Hugging Face API key (free)
- Microphone (for voice input)
- Internet connection (for API calls)

## 🚀 Installation

### 1. Clone/Download the Project

```bash
cd ai_tutor
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate:
- Windows: `venv\Scripts\activate`
- Mac/Linux: `source venv/bin/activate`

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

**Note for Windows users**: If `pyaudio` installation fails, download the wheel file from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio) and install:
```bash
pip install PyAudio-0.2.14-cp312-cp312-win_amd64.whl
```

### 4. Configure Environment Variables

The `.env` file is already configured with your Hugging Face API key.

## 📊 Initialize Vector Database

Before running the app, initialize the vector database:

```bash
python backend/vector_db.py
```

This will:
- Load educational documents from `data/` folder
- Create embeddings
- Store in ChromaDB

## 🎬 Running the Application

### Step 1: Start the Backend API

```bash
python backend/api.py
```

The API will be available at: `http://localhost:8000`
Documentation at: `http://localhost:8000/docs`

### Step 2: Start the Frontend

In a new terminal (with virtual environment activated):

```bash
streamlit run app.py
```

The app will open in your browser at: `http://localhost:8501`

## 💬 Usage

### Text Input
1. Type your question in the text box
2. Click "Send"
3. Watch the mascot's emotion change
4. Listen to the audio response

### Voice Input
1. Switch to "Voice Input" tab
2. Click "Start Recording"
3. Speak your question (5 seconds)
4. The system will transcribe, process, and respond

### Example Questions
- "What is supervised learning?"
- "Explain neural networks"
- "What is the difference between overfitting and underfitting?"
- "Tell me about TensorFlow"
- "How does gradient descent work?"

## 📁 Project Structure

```
ai_tutor/
├── backend/
│   ├── __init__.py
│   ├── vector_db.py       # Vector database management
│   ├── rag_chain.py        # RAG pipeline and LLM integration
│   └── api.py              # FastAPI server
├── data/
│   ├── ml_basics.txt       # Machine Learning content
│   ├── deep_learning.txt   # Deep Learning content
│   └── python_ml_libraries.txt  # Python libraries content
├── utils/
│   ├── __init__.py
│   ├── speech_to_text.py   # STT module
│   └── text_to_speech.py   # TTS module
├── temp_audio/             # Temporary audio files
├── chroma_db/              # Vector database storage
├── app.py                  # Streamlit frontend
├── requirements.txt        # Dependencies
├── .env                    # Environment variables
└── README.md               # This file
```

## 🔧 API Endpoints

### POST /query
Answer a single query without conversation context

**Request:**
```json
{
  "query": "What is machine learning?"
}
```

**Response:**
```json
{
  "text": "Machine Learning is...",
  "emotion": "explaining",
  "sources": ["data/ml_basics.txt"]
}
```

### POST /chat
Multi-turn conversation with context

**Request:**
```json
{
  "query": "Can you explain more?",
  "session_id": "optional-session-id"
}
```

**Response:**
```json
{
  "text": "Certainly! ...",
  "emotion": "explaining",
  "sources": ["data/ml_basics.txt"],
  "session_id": "generated-or-provided-id"
}
```

## 🎨 Mascot Emotions

The mascot displays different emotions based on the conversation:

- **😊 Happy**: Greetings, positive feedback
- **🤔 Thinking**: "How" or "Why" questions
- **👨‍🏫 Explaining**: Educational responses, "What" questions
- **😐 Neutral**: Default state

## 🧪 Testing

### Test Vector Database
```bash
python backend/vector_db.py
```

### Test RAG Chain
```bash
python backend/rag_chain.py
```

### Test STT
```bash
python utils/speech_to_text.py
```

### Test TTS
```bash
python utils/text_to_speech.py
```

### Test API
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query": "What is supervised learning?"}'
```

## 📦 Technologies Used

- **Backend**: FastAPI, LangChain, ChromaDB
- **LLM**: Hugging Face Mistral-7B-Instruct
- **Embeddings**: sentence-transformers/all-MiniLM-L6-v2
- **STT**: Google Speech Recognition (via SpeechRecognition library)
- **TTS**: Google Text-to-Speech (gTTS)
- **Frontend**: Streamlit
- **Language**: Python 3.12.4

## 🐛 Troubleshooting

### API Connection Error
- Ensure the backend API is running on port 8000
- Check if firewall is blocking the connection

### PyAudio Installation Error
- Download the appropriate wheel file for your Python version
- Install manually using pip

### Vector Database Not Found
- Run `python backend/vector_db.py` to initialize

### Microphone Not Working
- Check microphone permissions in system settings
- Ensure microphone is not being used by another application

### Hugging Face API Errors
- Check if API key is correct in `.env`
- Model might be loading (wait 20-30 seconds on first call)
- Check your internet connection

## 🚀 Future Enhancements

- [ ] Add more educational content (Computer Vision, NLP, etc.)
- [ ] Implement better mascot animations with Lottie
- [ ] Add support for uploading custom documents
- [ ] Implement user authentication
- [ ] Add progress tracking and learning paths
- [ ] Support for multiple languages
- [ ] Export conversation history

## 📝 License

This project is created for educational purposes.

## 👨‍💻 Developer

Created for Revin Techno Solutions assessment.

## 📧 Support

For issues or questions, please check the troubleshooting section or create an issue in the repository.
