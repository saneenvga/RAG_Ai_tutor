# 🚀 Step-by-Step Setup Guide for AI Tutor

Follow these steps carefully to set up and run the AI Tutor project.

## ✅ Prerequisites Checklist

- [ ] Python 3.12.4 installed
- [ ] Internet connection
- [ ] Microphone (for voice features)
- [ ] Hugging Face account and API key

## 📝 Step 1: Navigate to Project Directory

Open PowerShell and navigate to the project:

```powershell
cd C:\Users\muham\OneDrive\Desktop\ai_tutor
```

## 📝 Step 2: Create Virtual Environment

```powershell
python -m venv venv
```

Wait for the virtual environment to be created (takes 30-60 seconds).

## 📝 Step 3: Activate Virtual Environment

```powershell
venv\Scripts\activate
```

You should see `(venv)` at the beginning of your command prompt.

## 📝 Step 4: Upgrade pip (Optional but Recommended)

```powershell
python -m pip install --upgrade pip
```

## 📝 Step 5: Install Dependencies

```powershell
pip install -r requirements.txt
```

**Important Notes:**
- This will take 5-10 minutes
- If you see errors about `pyaudio`, see the PyAudio fix section below

### PyAudio Installation Fix (If Needed)

If `pyaudio` fails to install:

1. Download the wheel file from: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
2. Choose: `PyAudio-0.2.14-cp312-cp312-win_amd64.whl` (for Python 3.12 on Windows 64-bit)
3. Save to Downloads folder
4. Install it:

```powershell
pip install "$env:USERPROFILE\Downloads\PyAudio-0.2.14-cp312-cp312-win_amd64.whl"
```

5. Then continue with:

```powershell
pip install -r requirements.txt
```

## 📝 Step 6: Verify Installation

Check if all packages are installed:

```powershell
pip list
```

You should see packages like: `fastapi`, `streamlit`, `langchain`, `chromadb`, etc.

## 📝 Step 7: Initialize Vector Database

This step creates the knowledge base:

```powershell
python backend\vector_db.py
```

**Expected output:**
```
Loading documents from ./data...
Loaded 3 documents
Split into X chunks
Creating new vector store...
Vector store ready!
```

This takes 2-3 minutes on first run as it downloads the embedding model.

## 📝 Step 8: Test Individual Components (Optional)

### Test RAG Chain

```powershell
python backend\rag_chain.py
```

### Test Text-to-Speech

```powershell
python utils\text_to_speech.py
```

This creates a `test_output.mp3` file. Play it to verify TTS works.

## 📝 Step 9: Start the Backend API

Open a terminal (keep it open):

```powershell
cd C:\Users\muham\OneDrive\Desktop\ai_tutor
venv\Scripts\activate
python backend\api.py
```

**Expected output:**
```
Loading existing vector store...
Vector store ready!
INFO:     Started server process
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Keep this terminal running!**

## 📝 Step 10: Start the Streamlit App

Open a **NEW** PowerShell terminal:

```powershell
cd C:\Users\muham\OneDrive\Desktop\ai_tutor
venv\Scripts\activate
streamlit run app.py
```

**Expected output:**
```
You can now view your Streamlit app in your browser.

Local URL: http://localhost:8501
Network URL: http://192.168.x.x:8501
```

Your browser should automatically open the app!

## 🎉 Step 11: Test the Application

### Test Text Input

1. In the app, type: "What is machine learning?"
2. Click "Send"
3. Watch the mascot change emotion
4. Listen to the audio response

### Test Voice Input

1. Switch to "Voice Input" tab
2. Click "Start Recording"
3. Speak clearly: "Explain supervised learning"
4. Wait for transcription and response

## 🔧 Troubleshooting

### Issue: "Module not found" errors

**Solution:** Make sure virtual environment is activated (you should see `(venv)` in prompt)

### Issue: API connection refused

**Solution:** Ensure backend API is running in another terminal

### Issue: Vector database not found

**Solution:** Run `python backend\vector_db.py` again

### Issue: Microphone not working

**Solutions:**
1. Check Windows microphone permissions: Settings > Privacy > Microphone
2. Allow Python to access microphone
3. Restart the app

### Issue: Hugging Face API timeout

**Solutions:**
1. Check internet connection
2. Wait 20-30 seconds on first request (model is loading)
3. Try again

### Issue: Port already in use

**Solution for API (port 8000):**
```powershell
netstat -ano | findstr :8000
taskkill /PID <PID_NUMBER> /F
```

**Solution for Streamlit (port 8501):**
```powershell
netstat -ano | findstr :8501
taskkill /PID <PID_NUMBER> /F
```

## 🎯 Quick Start (After Initial Setup)

After the first setup, you can quickly start the app:

### Terminal 1 - Start API:
```powershell
cd C:\Users\muham\OneDrive\Desktop\ai_tutor
venv\Scripts\activate
python backend\api.py
```

### Terminal 2 - Start App:
```powershell
cd C:\Users\muham\OneDrive\Desktop\ai_tutor
venv\Scripts\activate
streamlit run app.py
```

Or use the batch files:
- Double-click `start_api.bat` (after activating venv)
- Double-click `start_app.bat` (after activating venv)

## 📊 Verify Everything is Working

### Check API Health

Open browser: http://localhost:8000/health

Should show: `{"status": "healthy", "message": "API is running"}`

### Check API Documentation

Open browser: http://localhost:8000/docs

You should see interactive API documentation.

### Check Streamlit App

Open browser: http://localhost:8501

You should see the AI Tutor interface with mascot.

## 🎬 Creating Demo Video

For your assessment submission:

1. Use OBS Studio or Windows Game Bar (Win + G) to record
2. Show the complete flow:
   - Starting the app
   - Text input question → mascot responds
   - Voice input question → mascot responds with audio
   - Mascot emotion changes
3. Keep video under 5 minutes

## 📋 Submission Checklist

- [ ] Code works locally
- [ ] All dependencies in requirements.txt
- [ ] README.md is complete
- [ ] .gitignore includes sensitive files
- [ ] Demo video recorded
- [ ] Architecture slides prepared
- [ ] GitHub repository created
- [ ] Code is well commented

## 🚀 Next Steps

1. Test all features thoroughly
2. Record demo video
3. Create architecture slides
4. Push to GitHub
5. Submit for assessment

## 📞 Need Help?

Common commands to remember:

- **Activate venv**: `venv\Scripts\activate`
- **Start API**: `python backend\api.py`
- **Start App**: `streamlit run app.py`
- **Check running processes**: `netstat -ano | findstr :8000`
- **Stop process**: `Ctrl + C` in terminal

Good luck with your assessment! 🎉
