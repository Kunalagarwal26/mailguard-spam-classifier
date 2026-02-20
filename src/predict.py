import pickle
import re

# Load model
with open("models/spam_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("models/vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)


def clean_text(text):
    if not isinstance(text, str):
        return ""

    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)

    return text


def predict_message(message):
    cleaned = clean_text(message)

    vectorized = vectorizer.transform([cleaned])

    prediction = model.predict(vectorized)[0]

    # Confidence
    if hasattr(model, "predict_proba"):
        proba = model.predict_proba(vectorized)[0]
        confidence = max(proba) * 100
    else:
        confidence = 0

    label = "SPAM" if prediction == 1 else "HAM"

    # Suspicious words
    spam_words = ["win", "free", "lottery", "offer", "urgent", "money"]
    found_words = [word for word in spam_words if word in cleaned]

    return label, round(confidence, 2), found_words