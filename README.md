# 📰 AI Fake News Detection

An AI-powered Fake News Detection System built using Flask, Machine Learning, and TF-IDF + Logistic Regression.

---

## Features

- Detects Fake / Real News
- Confidence Score
- News Category Detection
- English Support
- Hindi Detection
- AI Explanation
- Recommendations
- Fact Check Links
- Responsive Dashboard
- Professional UI

---

## Technology Stack

- Python
- Flask
- Scikit-Learn
- TF-IDF
- Logistic Regression
- Bootstrap 5
- JavaScript
- HTML/CSS

---

## Folder Structure

```
Fake-News-Detection-AI/

app.py

model/
    train_model.py
    best_model_Logistic_Regression.joblib
    tfidf_vectorizer.joblib

utils/
    predictor.py
    preprocessing.py
    explain.py
    language.py
    categories.py

templates/
    index.html

static/
    css/
    js/
    images/

dataset/
    Fake.csv
    True.csv

reports/

requirements.txt
README.md
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/username/Fake-News-Detection-AI.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Train model

```bash
python model/train_model.py
```

Run Flask

```bash
python app.py
```

Open

```
http://127.0.0.1:5000
```

---

## API

POST

```
/predict
```

Input

```json
{
    "text":"News article..."
}
```

Output

```json
{
    "prediction":"Real",
    "confidence":94.81,
    "category":"Politics"
}
```

---

## Model

TF-IDF Vectorizer

Logistic Regression

Accuracy

Approximately **98%** on the training dataset.

---

## Future Improvements

- DistilBERT
- IndicBERT
- Multilingual Translation
- Explainable AI
- OCR
- URL Verification

---

## Author

Rahul Kumar Verma

B.Tech CSE

ABES Engineering College

---

## License

MIT License