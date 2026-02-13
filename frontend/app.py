import streamlit as st
import requests
import matplotlib.pyplot as plt

# Backend_URL = "http://backend:8000"
BACKEND_URL = "http://localhost:8000"

st.set_page_config(
    page_title="Sentiment Analyzer",
    layout="centered"
)

# ----------------------------------
# Custom Styling (UNCHANGED)
# ----------------------------------
st.markdown("""
    <style>
        .main-title {
            text-align: center;
            font-size: 36px;
            font-weight: 600;
            margin-bottom: 10px;
        }
        .sub-text {
            text-align: center;
            color: #666;
            margin-bottom: 30px;
        }
        .input-card {
            padding: 20px;
            border-radius: 12px;
            border: 1px solid #e6e6e6;
            margin-bottom: 20px;
        }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">Sentiment Analysis</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-text">Analyze sentiment from text or document files</div>', unsafe_allow_html=True)

# ----------------------------------
# Input Mode Selector (UNCHANGED)
# ----------------------------------
col1, col2 = st.columns(2)

with col1:
    text_button = st.button("Text Input", use_container_width=True)

with col2:
    file_button = st.button("File Upload", use_container_width=True)

if "mode" not in st.session_state:
    st.session_state.mode = "Text"

if text_button:
    st.session_state.mode = "Text"

if file_button:
    st.session_state.mode = "File"

st.markdown("---")

# ----------------------------------
# Inputs (FIXED LABEL WARNINGS)
# ----------------------------------
if st.session_state.mode == "Text":
    st.markdown("#### Enter Your Text")
    text = st.text_area(
        "Text Input",
        height=150,
        placeholder="Type your text here...",
        label_visibility="collapsed"
    )
    uploaded_file = None

elif st.session_state.mode == "File":
    st.markdown("#### Upload Document")
    uploaded_file = st.file_uploader(
        "Upload File",
        type=["txt", "pdf", "docx"],
        label_visibility="collapsed"
    )
    text = None

# ----------------------------------
# Analyze Button (NO RERUN LOGIC)
# ----------------------------------
st.markdown("")
analyze = st.button("Analyze Sentiment", use_container_width=True)

# ----------------------------------
# Processing
# ----------------------------------
if analyze:

    if st.session_state.mode == "Text" and text:
        response = requests.post(
            f"{BACKEND_URL}/analyze",
            json={"text": text}
        )
        result = response.json()

    elif st.session_state.mode == "File" and uploaded_file:
        files = {"file": uploaded_file}
        response = requests.post(
            f"{BACKEND_URL}/analyze-file",
            files=files
        )
        result = response.json()

    else:
        st.warning("Please provide valid input.")
        st.stop()

    sentiment = result["sentiment"]
    confidence = result["confidence"]
    probabilities = result["probabilities"]

    st.markdown("---")
    st.subheader("Result")

    # -----------------------------
    # Large Centered Sentiment Card
    # -----------------------------
    if sentiment:

        if sentiment == "Positive":
            bg_color = "#d4edda"
            text_color = "#155724"

        elif sentiment == "Negative":
            bg_color = "#f8d7da"
            text_color = "#721c24"

        elif sentiment == "Neutral":
            bg_color = "#fff3cd"
            text_color = "#856404"

        else:
            bg_color = "#e2e3e5"
            text_color = "#383d41"

        st.markdown(f"""
            <div style="
                background-color:{bg_color};
                padding:30px;
                border-radius:15px;
                text-align:center;
                margin-top:20px;
                margin-bottom:20px;
            ">
                <div style="
                    font-size:42px;
                    font-weight:700;
                    color:{text_color};
                ">
                    {sentiment}
                </div>
                <div style="
                    font-size:20px;
                    margin-top:10px;
                    color:{text_color};
                ">
                    Confidence: {confidence:.2f}
                </div>
            </div>
        """, unsafe_allow_html=True)

    # -----------------------------
    # Probability Chart
    # -----------------------------
    if probabilities:
        fig, ax = plt.subplots()
        ax.bar(probabilities.keys(), probabilities.values())
        ax.set_ylim(0, 1)
        ax.set_title("Sentiment Probability Distribution")
        st.pyplot(fig)
