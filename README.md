# MailGuard – AI Spam Detection System

MailGuard is a simple and powerful **AI-based spam message classifier** built using **Machine Learning and Streamlit**.
It can detect whether a message is **SPAM 🚨 or HAM ✅ (safe)** in real-time.

## Features

- 🔍 Detects spam messages instantly
- 🤖 Machine Learning model (Naive Bayes)
- 📊 Shows prediction with confidence score
- 🧹 Clear button to reset input and result
- 🌐 Interactive web app using Streamlit
- ⚡ Fast and lightweight

## Tech Stack

- Python
- Scikit-learn
- Pandas
- Streamlit
- Pickle (for model saving)

## Project Structure

```
mailguard-spam-classifier/
│
├── app/
│   └── app.py              # Streamlit frontend
│
├── models/
│   ├── spam_model.pkl      # Trained ML model
│   └── vectorizer.pkl      # TF-IDF vectorizer
│
├── notebooks/
│   └── spam_classifier.ipynb   # Model training notebook
│
├── src/
│   └── predict.py          # Testing script (CLI)
│
├── requirements.txt
└── README.md
```

## How It Works

1. User enters a message
2. Text is cleaned (lowercase, remove symbols)
3. Message is converted into numbers using **TF-IDF vectorizer**
4. ML model predicts:
   - `SPAM 🚨`
   - `HAM ✅`

5. Result is shown with confidence score

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/your-username/mailguard-spam-classifier.git
cd mailguard-spam-classifier
```

### 2. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
streamlit run app/app.py
```

### 5. Open in browser

[http://localhost:8501](http://localhost:8501)

## Example

| Message                    | Prediction |
| -------------------------- | ---------- |
| You won a lottery!!!       | SPAM 🚨    |
| Let's meet tomorrow        | HAM ✅     |
| Claim your free prize now! | SPAM 🚨    |

## Model Details

- Algorithm: **Multinomial Naive Bayes**
- Text Processing: **TF-IDF Vectorization**
- Accuracy: ~97%
