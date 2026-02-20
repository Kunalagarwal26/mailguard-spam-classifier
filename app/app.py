import streamlit as st
import pickle
import re
import os
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

model_path = os.path.join(BASE_DIR, "models", "spam_model.pkl")
vectorizer_path = os.path.join(BASE_DIR, "models", "vectorizer.pkl")

with open(model_path, "rb") as f:
    model = pickle.load(f)

with open(vectorizer_path, "rb") as f:
    vectorizer = pickle.load(f)

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)
    return text
def predict_message(message):
    cleaned = clean_text(message)
    vectorized = vectorizer.transform([cleaned])

    prediction = model.predict(vectorized)[0]
    prob = model.predict_proba(vectorized)[0]

    confidence = round(max(prob) * 100, 2)

    return ("SPAM" if prediction == 1 else "HAM", confidence)

def clear_all():
    st.session_state.input_text = ""
    st.session_state.result = None
st.set_page_config(page_title="MailGuard", layout="centered")

st.markdown(
    """
    <h1 style='text-align:center;'>📩 MailGuard</h1>
    <p style='text-align:center;'>AI-Powered Spam Detection System</p>
    <hr>
    """,
    unsafe_allow_html=True
)
if "input_text" not in st.session_state:
    st.session_state.input_text = ""

if "result" not in st.session_state:
    st.session_state.result = None

user_input = st.text_area(
    "📩 Enter your message:",
    key="input_text",
    height=150
)
col1, col2 = st.columns(2)

with col1:
    analyze = st.button("🔍 Analyze Message")

with col2:
    st.button("🧹 Clear", on_click=clear_all)

if analyze and user_input.strip() != "":
    result, confidence = predict_message(user_input)
    st.session_state.result = (result, confidence)

if st.session_state.result:
    result, confidence = st.session_state.result

    if result == "SPAM":
        st.error(f"🚨 SPAM detected ({confidence}%)")
    else:
        st.success(f"✅ HAM (Safe Message) ({confidence}%)")

st.markdown("---")
st.markdown(
    "<p style='text-align:center;'>Built with Machine Learning & Streamlit using ChatGPT</p>",
    unsafe_allow_html=True
)