import streamlit as st
from ibm_watson import TextToSpeechV1
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
import os
import time

# -------------------------
# IBM Watson TTS Setup
# -------------------------
apikey = "OxBikws3gO_ZU_ThuJomcV98QxRiApF19fyY409GPgHg"
url = "https://api.au-syd.text-to-speech.watson.cloud.ibm.com/instances/aa5b73c4-b46d-43b8-9c74-f42bbb712f7e"
authenticator = IAMAuthenticator(apikey)
tts = TextToSpeechV1(authenticator=authenticator)
tts.set_service_url(url)

# -------------------------
# Streamlit App
# -------------------------
st.set_page_config(page_title="EchoVerse", layout="wide")

# 10. Theme Toggle
theme = st.sidebar.radio("Theme", ["Default", "Dark", "Light"])
if theme == "Dark":
    st.markdown(
        """
        <style>
        body, .stApp { background: #222 !important; color: #fff !important; }
        h1, h2, h3, h4, h5, h6, p, label, .stMarkdown, .stSubheader {
            color: #fff !important;
        }
        .block-container {
            background: #333 !important;
        }
        .css-1v0mbdj, .css-1lcbmhc, .css-1y4p8pa, .css-1q8dd3e, .css-1c7y2kd, .css-1v3fvcr, .css-1r6slb0, .css-1wmy9hl {
            color: #fff !important;
        }
        </style>
        """, unsafe_allow_html=True
    )
elif theme == "Light":
    st.markdown(
        """
        <style>
        body, .stApp { background: #f8fafc !important; color: #222 !important; }
        h1, h2, h3, h4, h5, h6, p, label, .stMarkdown, .stSubheader {
            color: #222 !important;
        }
        .block-container {
            background: #fff !important;
        }
        /* Sidebar text color fix for visibility */
        .css-1v0mbdj, .css-1lcbmhc, .css-1y4p8pa, .css-1q8dd3e, .css-1c7y2kd, .css-1v3fvcr, .css-1r6slb0, .css-1wmy9hl {
            color: #fff !important;
        }
        </style>
        """, unsafe_allow_html=True
    )
elif theme == "Default":
    st.markdown(
        """
        <style>
        body, .stApp {
            background: linear-gradient(135deg, #1e3c72 80%, #f8fafc 100%) !important;
            min-height: 100vh;
        }
        .block-container {
            background: rgba(255,255,255,0.90);
            border-radius: 24px;
            padding: 32px;
            box-shadow: 0 8px 32px rgba(30,60,114,0.18);
        }
        h1, h2, h3, h4, h5, h6 {
            color: #2a5298 !important;
            text-shadow: 2px 2px 12px #f8fafc99;
            font-family: 'Segoe UI', 'Montserrat', Arial, sans-serif;
            font-weight: 700;
            font-size: 2rem;
        }
        p, label, .stMarkdown, .stSubheader {
            color: #1e3c72 !important;
            font-family: 'Segoe UI', 'Montserrat', Arial, sans-serif;
            font-size: 1.15rem;
        }
        .stTextInput, .stTextArea, .stFileUploader, .stRadio, .stSelectbox {
            color: #2a5298 !important;
            background: #f8fafc !important;
            border-radius: 10px;
            font-family: 'Segoe UI', 'Montserrat', Arial, sans-serif;
            font-size: 1.08rem;
        }
        .stButton>button, .stDownloadButton>button {
            background: linear-gradient(90deg, #fbc2eb, #a6c1ee, #2a5298);
            color: #fff !important;
            font-weight: bold;
            border-radius: 12px;
            box-shadow: 0 4px 16px #2a529833;
            font-size: 1.15rem;
            transition: background 0.3s, color 0.3s;
        }
        .stButton>button:hover, .stDownloadButton>button:hover {
            background: linear-gradient(90deg, #f7d06c, #ff6b6b, #2a5298);
            color: #fff !important;
        }
        .stColumn {
            border-radius: 16px;
            box-shadow: 0 2px 12px #2a529822;
            background: rgba(255,255,255,0.7);
            padding: 16px;
        }
        /* Sidebar text color for default theme */
        .css-1v0mbdj, .css-1lcbmhc, .css-1y4p8pa, .css-1q8dd3e, .css-1c7y2kd, .css-1v3fvcr, .css-1r6slb0, .css-1wmy9hl {
            color: #fff !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

st.title("🎧 EchoVerse – AI Audiobook Creator")
st.write("Convert your text into expressive audio with tone customization.")

# 8. Help Tooltips
st.info("ℹ Upload your text, select a tone, and generate an expressive audiobook narration.")

# -------------------------
# Input Section
# -------------------------
st.subheader("Step 1: Upload or Paste Text")
uploaded_file = st.file_uploader("Upload a .txt file", type="txt", help="Upload a plain text file for narration.")
user_text = ""

if uploaded_file is not None:
    user_text = uploaded_file.read().decode("utf-8")
else:
    user_text = st.text_area("Or paste your text here:", help="Paste any text you want to convert to audio.")

# 2. Error Handling & Feedback
if uploaded_file is None and not user_text.strip():
    st.warning("Please upload a file or paste some text to continue.")

# -------------------------
# Tone Selection
# -------------------------
st.subheader("Step 2: Choose Narration Tone")
tone = st.radio("Select tone:", ["Neutral", "Suspenseful", "Inspiring", "Custom"], help="Choose the style for your narration.")

# 9. Customizable Tones
custom_tone = ""
if tone == "Custom":
    custom_tone = st.text_input("Describe your custom tone (e.g., 'Motivational, energetic')", help="Type any style or mood you want.")

# -------------------------
# Text Rewriting (Simulated Watsonx Granite)
# -------------------------
def rewrite_text(text, tone, custom_tone=""):
    if tone == "Neutral":
        return text
    elif tone == "Suspenseful":
        return "⚡ Suspenseful Rewrite:\n\n" + text.replace(".", "... Suddenly,")
    elif tone == "Inspiring":
        return "✨ Inspiring Rewrite:\n\n" + text.replace(".", "! Let this inspire you.")
    elif tone == "Custom" and custom_tone:
        return f"🎨 {custom_tone} Version:\n\n" + text.replace(".", f"! ({custom_tone})")
    return text

if "rewritten_text" not in st.session_state:
    st.session_state.rewritten_text = ""

# 1. Progress Indicator for Rewrite
if st.button("Rewrite Text"):
    if user_text.strip():
        with st.spinner("Rewriting text..."):
            time.sleep(1)  # Simulate delay
            st.session_state.rewritten_text = rewrite_text(user_text, tone, custom_tone)
        st.success("Text rewritten successfully!")
    else:
        st.error("No text provided.")

# 3. Preview & Edit Rewritten Text
if st.session_state.rewritten_text:
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Original Text")
        st.write(user_text)
    with col2:
        st.subheader(f"{tone} Version")
        edited_text = st.text_area("Edit rewritten text before audio:", st.session_state.rewritten_text)
        st.session_state.rewritten_text = edited_text

# -------------------------
# Generate Audio
# -------------------------
st.subheader("Step 3: Generate Audio Narration")

voice = st.selectbox("Choose Voice:", [
    "en-US_AllisonV3Voice",
    "en-US_LisaV3Voice",
    "en-US_MichaelV3Voice"
], help="Select a voice for narration.")

# 1. Progress Indicator for Audio
if st.button("Create Audio"):
    if st.session_state.rewritten_text:
        with st.spinner("Generating audio..."):
            try:
                with open("output.mp3", "wb") as audio_file:
                    response = tts.synthesize(
                        text=st.session_state.rewritten_text,
                        voice=voice,
                        accept="audio/mp3"
                    ).get_result()
                    audio_file.write(response.content)
                st.success("Audio generated successfully!")
                st.audio("output.mp3", format="audio/mp3")
                with open("output.mp3", "rb") as file:
                    st.download_button("⬇ Download Narration", file, file_name="EchoVerse_Audiobook.mp3")
            except Exception as e:
                st.error(f"Audio generation failed: {e}")
    else:
        st.warning("Please rewrite the text before generating audio.")

# 7. Save/Load Projects
st.sidebar.header("Session Management")
if st.sidebar.button("Save Session"):
    with open("session.txt", "w", encoding="utf-8") as f:
        f.write(st.session_state.rewritten_text)
    st.sidebar.success("Session saved!")
if st.sidebar.button("Load Session"):
    if os.path.exists("session.txt"):
        with open("session.txt", "r", encoding="utf-8") as f:
            st.session_state.rewritten_text = f.read()
        st.sidebar.success("Session loaded!")
    else:
        st.sidebar.error("No saved session found.")

# 5. Responsive Layout (already using columns, can add expanders)
with st.expander("Show Advanced Options"):
    st.write("More features coming soon!")