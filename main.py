import streamlit as st
from openai import OpenAI
import os
from dotenv import load_dotenv
import tempfile

# Load API Key
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=OPENAI_API_KEY)

# Streamlit Page Setup
st.set_page_config(page_title="AI Poem Creator", page_icon="🌸", layout="centered")

# Custom CSS Styling
st.markdown("""
<style>
    body {
        color: #ffffff;
        background-color: #111217;
    }

    .centered-text {
        text-align: center;
    }

    /* TEXTAREA FIX → make input text Black */
    .stTextArea textarea {
        background-color: #ffe8ef !important;
        color: #000000 !important;       /* <-- TEXT COLOR */
        border-radius: 12px !important;
        border: 2px solid #ff9fcb !important;
        padding: 14px !important;
        font-size: 16px !important;
        font-weight: 500 !important;
    }

    label, .stSelectbox div, .stMarkdown p {
        color: #ffffff !important;
    }

    div.stButton > button {
        background-color: #ff69b4 !important;
        color: white !important;
        border-radius: 10px;
        padding: 10px 18px;
        font-size: 18px;
        border: none;
        transition: 0.2s ease-in-out;
    }

    div.stButton > button:hover {
        background-color: #ff8fcf !important;
        transform: translateY(-1px);
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("<h1 class='centered-text'>🌸 AI Poem Generator 🌸</h1>", unsafe_allow_html=True)
st.markdown("<p class='centered-text'>Write a beautiful poem for someone special ✨</p>", unsafe_allow_html=True)

# Inputs
poem_topic = st.text_area("✍️ What should the poem be about?")

poem_style = st.selectbox(
    "🎨 Choose the poem style:",
    ["Romantic", "Funny", "Devotional", "Heartfelt", "Short & Sweet"]
)

voice = st.selectbox(
    "🎤 Choose narration voice:",
    ["alloy", "verse", "aria", "coral"]  # OpenAI TTS voices
)

# Generate Button
if st.button("Generate Poem 💐"):
    if not poem_topic.strip():
        st.warning("Please enter a poem topic first.")
    else:
        with st.spinner("Creating your poem... 🎀"):
            prompt = f"Write a {poem_style.lower()} poem. Topic: {poem_topic}"

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a warm and expressive poet."},
                    {"role": "user", "content": prompt}
                ]
            )

            poem = response.choices[0].message.content
            st.success("Your poem is ready! 💞")
            st.write(poem)

            # Download Poem Text
            st.download_button(
                "📥 Download Poem as Text",
                data=poem,
                file_name="poem.txt"
            )

            # Generate TTS Audio
            with st.spinner("Generating voice narration 🎧"):
                audio_response = client.audio.speech.create(
                    model="tts-1",
                    voice=voice,
                    input=poem
                )

                # Save to temp file
                with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp:
                    tmp.write(audio_response.read())
                    audio_file_path = tmp.name

                st.audio(audio_file_path, format="audio/mp3")

                st.download_button(
                    "🔊 Download Narration (MP3)",
                    data=open(audio_file_path, "rb").read(),
                    file_name="poem_narration.mp3",
                    mime="audio/mpeg"
                )
