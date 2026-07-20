# Fake News Detection AI - Architecture

## Overview

The Fake News Detection AI project is a Flask-based web application that predicts whether a news article is **Real** or **Fake** using Machine Learning.

---

# System Architecture

```
                User
                  │
                  ▼
        HTML / CSS / JavaScript
                  │
                  ▼
            Flask (app.py)
                  │
      ┌───────────┴───────────┐
      ▼                       ▼
 Predictor.py            Language.py
      │                       │
      ▼                       ▼
 TF-IDF Vectorizer      Language Detection
      │
      ▼
 Logistic Regression
      │
      ▼
 Prediction Result
      │
      ▼
 Explain.py
      │
      ▼
 JSON Response
      │
      ▼
 Browser Dashboard
```

---

# Project Modules

## Frontend

- HTML5
- CSS3
- Bootstrap 5
- JavaScript

Responsible for

- User Interface
- Sending API requests
- Displaying predictions
- Showing confidence
- Showing explanation

---

## Backend

Flask

Responsible for

- API
- Model loading
- Prediction
- Error handling

---

## Machine Learning

Algorithm

- Logistic Regression

Vectorizer

- TF-IDF

Input

News Article

Output

Real / Fake

---

## Utility Modules

### predictor.py

Loads

- Model
- Vectorizer

Predicts

- Real/Fake
- Confidence
- Risk
- Keywords

---

### preprocessing.py

Performs

- Lowercase
- URL Removal
- HTML Removal
- Punctuation Removal
- Space Normalization

---

### language.py

Detects

- English
- Hindi

---

### explain.py

Generates

- Explanation
- Recommendations
- Fact-check websites

---

### categories.py

Predicts

- Politics
- Sports
- Technology
- Business
- Health
- Entertainment

---

# Reports Generated

- Confusion Matrix
- ROC Curve
- Accuracy Graph
- Feature Importance

---

# Future Architecture

Replace

TF-IDF + Logistic Regression

with

DistilBERT

or

IndicBERT

for multilingual prediction.