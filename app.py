import streamlit as st
import requests
import uuid
import os
import base64
from utils.speech_to_text import SpeechToText
from utils.text_to_speech import TextToSpeech
import time
import streamlit as st
import base64
@st.cache_resource
def load_rag_chain():
    from backend.rag_chain import RAGChain
    return RAGChain()

@st.cache_resource
def load_tts():
    from utils.text_to_speech import TextToSpeech
    return TextToSpeech()

st.set_page_config(
    page_title="AI Tutor - ML & AI Learning Assistant",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>
    .main-header {
        text-align: center;
        color: #1E88E5;
        padding: 20px;
    }
    .mascot-container {
        text-align: center;
        padding: 30px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 20px;
        margin: 20px 0;
    }
    .mascot-emoji {
        font-size: 120px;
        animation: bounce 2s infinite;
    }
    .emotion-text {
        font-size: 24px;
        color: white;
        margin-top: 10px;
    }
    @keyframes bounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-20px); }
    }
    textarea, input[type="text"] {
        background-color: #252537 !important;
        color: #FFFFFF !important;
        border: 1px solid #555 !important;
        border-radius: 8px !important;
    }
    div.stButton > button {
        background-color: #E63946 !important;
        color: white !important;
        border-radius: 8px !important;
        border: none !important;
        font-weight: bold !important;
    }
    div.stButton > button:hover {
        background-color: #FF4757 !important;
    }
</style>
""", unsafe_allow_html=True)

EMOTION_EMOJIS = {
    "happy": "😊",
    "thinking": "🤔",
    "explaining": "👨‍🏫",
    "neutral": "😐"
}

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "current_emotion" not in st.session_state:
    st.session_state.current_emotion = "happy"
if "is_recording" not in st.session_state:
    st.session_state.is_recording = False

API_URL = "http://localhost:8000"
stt = SpeechToText()
tts = load_tts()
rag_chain = load_rag_chain()

def call_chat_api(query: str):
    """Send query to backend API"""
    try:
        response = requests.post(
            f"{API_URL}/chat",
            json={"query": query, "session_id": st.session_state.session_id},
            timeout=30
        )
        response.raise_for_status()
        return response.json()
    except Exception as e:
        st.error(f"Error calling API: {e}")
        return None



def generate_tts_and_play(text):
    """Play TTS voice and animate existing mascot (left side)."""
    import time
    from mutagen.mp3 import MP3

    audio_dir = "./temp_audio"
    os.makedirs(audio_dir, exist_ok=True)
    audio_path = os.path.join(audio_dir, "response.mp3")

    if os.path.exists(audio_path):
        os.remove(audio_path)

    success = tts.text_to_audio_file(text, audio_path)
    if not success or not os.path.exists(audio_path):
        st.warning(" Failed to generate or play audio.")
        return

    with open(audio_path, "rb") as f:
        audio_bytes = f.read()
    audio_base64 = base64.b64encode(audio_bytes).decode("utf-8")
    try:
        duration = MP3(audio_path).info.length
    except Exception:
        duration = 5

    mascot_placeholder = st.session_state.get("mascot_placeholder")
    if mascot_placeholder:
        mascot_placeholder.image("assets/mascot.gif", use_container_width=True)

    st.markdown(f"""
        <audio autoplay controls style="width:100%">
            <source src="data:audio/mp3;base64,{audio_base64}" type="audio/mp3">
        </audio>
    """, unsafe_allow_html=True)

    st.success("AI Tutor is speaking...")

    time.sleep(duration)
    if mascot_placeholder:
        mascot_placeholder.image("assets/mascot.png", use_container_width=True)

st.markdown('<h1 class="main-header"> AI Tutor - Your ML & AI Learning Assistant</h1>', unsafe_allow_html=True)

with st.sidebar:
    st.header(" Controls")
    if st.button(" New Conversation"):
        st.session_state.session_id = str(uuid.uuid4())
        st.session_state.chat_history = []
        st.session_state.current_emotion = "happy"
        st.session_state.is_recording = False
        st.rerun()

    st.divider()
    st.subheader(" Session Info")
    st.write(f"Session ID: `{st.session_state.session_id[:8]}...`")
    st.write(f"Messages: {len(st.session_state.chat_history)}")

    st.divider()
    st.subheader("ℹ About")
    st.write("This AI tutor specializes in Machine Learning and Artificial Intelligence topics.")
    st.write("Ask questions using text or voice!")

col1, col2 = st.columns([1, 2])

with col1:
    st.markdown("###  AI Tutor Mascot")

    if "audio_playing" not in st.session_state:
        st.session_state.audio_playing = False

    st.session_state.mascot_placeholder = st.empty()
    st.session_state.mascot_placeholder.image("assets/mascot.png", use_container_width=True)

    st.caption(f"Emotion: {st.session_state.current_emotion.title()}")


with col2:
    st.header(" Chat Interface")
    tab1, tab2 = st.tabs([" Text Input", " Voice Input"])

    with tab1:
        user_input = st.text_input("Type your question:", key="text_input", placeholder="e.g., What is supervised learning?")
        if st.button("Send", type="primary", key="send_text"):
            if user_input:
                with st.spinner(" Thinking..."):
                    response = call_chat_api(user_input)
                    if response:
                        st.session_state.chat_history.append({
                            "user": user_input,
                            "assistant": response["text"]
                        })
                        st.session_state.current_emotion = response["emotion"]
                        st.markdown("###  AI Tutor says:")
                        st.markdown(f"**{response['text']}**")
                        generate_tts_and_play(response["text"])

    with tab2:
        st.write(" Use Start and Stop buttons to record manually.")

        audio_file = "./temp_audio/manual_record.wav"
        os.makedirs("./temp_audio", exist_ok=True)

        col_a, col_b = st.columns(2)
        with col_a:
            if not st.session_state.is_recording:
                if st.button(" Start Recording"):
                    st.session_state.is_recording = True
                    st.success(" Recording started! Speak now...")
                    success = stt.save_audio_from_mic(audio_file, duration=5)  
                    if success and os.path.exists(audio_file):
                        st.session_state.is_recording = False
                        st.info(" Recording stopped automatically. Transcribing...")
                        transcribed_text = stt.transcribe_audio_file(audio_file)

                        if transcribed_text and not transcribed_text.startswith(("Sorry", "Error")):
                            st.info(f" You said: {transcribed_text}")
                            with st.spinner(" Getting AI response..."):
                                response = call_chat_api(transcribed_text)
                                if response:
                                    st.session_state.chat_history.append({
                                        "user": transcribed_text,
                                        "assistant": response["text"]
                                    })
                                    st.session_state.current_emotion = response["emotion"]
                                    st.markdown("###  AI Tutor says:")
                                    st.markdown(f"**{response['text']}**")
                                    generate_tts_and_play(response["text"])
                        else:
                            st.error(" Failed to transcribe audio.")
                    else:
                        st.error(" Could not record audio. Try again.")
        with col_b:
            if st.session_state.is_recording:
                if st.button(" Stop Recording"):
                    st.session_state.is_recording = False
                    st.info(" Recording stopped manually. Processing...")

                    if os.path.exists(audio_file):
                        st.success(" Audio captured! Transcribing...")
                        transcribed_text = stt.transcribe_audio_file(audio_file)

                        if transcribed_text and not transcribed_text.startswith(("Sorry", "Error")):
                            st.info(f" You said: {transcribed_text}")
                            with st.spinner(" Getting AI response..."):
                                response = call_chat_api(transcribed_text)
                                if response:
                                    st.session_state.chat_history.append({
                                        "user": transcribed_text,
                                        "assistant": response["text"]
                                    })
                                    st.session_state.current_emotion = response["emotion"]
                                    st.markdown("###  AI Tutor says:")
                                    st.markdown(f"**{response['text']}**")
                                    generate_tts_and_play(response["text"])
                        else:
                            st.error(" Failed to transcribe audio.")
                    else:
                        st.error(" No audio recorded. Try again.")

st.divider()
for chat in st.session_state.chat_history:
    st.markdown(f"** You:** {chat['user']}")
    st.markdown(f"** AI Tutor:** {chat['assistant']}")

st.divider()
st.markdown("""
<div style='text-align: center; color: gray;'>
    <p>Built with using Streamlit, LangChain, and Hugging Face</p>
    <p> Topics: Machine Learning | Deep Learning | Python ML Libraries</p>
</div>
""", unsafe_allow_html=True)
