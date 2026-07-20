import os
import re
import string
import joblib
import warnings

import numpy as np
import pandas as pd

import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    roc_curve,
    auc
)

warnings.filterwarnings("ignore")

# =====================================================
# Paths
# =====================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATASET_DIR = os.path.join(BASE_DIR, "dataset")

MODEL_DIR = os.path.join(BASE_DIR, "model")

REPORT_DIR = os.path.join(BASE_DIR, "reports")

os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(REPORT_DIR, exist_ok=True)

FAKE_PATH = os.path.join(DATASET_DIR, "Fake.csv")
TRUE_PATH = os.path.join(DATASET_DIR, "True.csv")

# =====================================================
# Load Dataset
# =====================================================

print("=" * 60)
print("Loading datasets...")
print("=" * 60)

fake_df = pd.read_csv(FAKE_PATH)
true_df = pd.read_csv(TRUE_PATH)

fake_df["label"] = 0
true_df["label"] = 1

print("Fake News :", len(fake_df))
print("Real News :", len(true_df))

# =====================================================
# Merge Dataset
# =====================================================

dataset = pd.concat(
    [fake_df, true_df],
    ignore_index=True
)

dataset = dataset.sample(
    frac=1,
    random_state=42
).reset_index(drop=True)

print("Total Samples :", len(dataset))

# =====================================================
# Combine Title + Text
# =====================================================

dataset["content"] = (
    dataset["title"].fillna("") +
    " " +
    dataset["text"].fillna("")
)

# =====================================================
# Cleaning Function
# =====================================================

def clean_text(text):

    text = str(text).lower()

    text = re.sub(r"http\\S+", " ", text)
    text = re.sub(r"www\\S+", " ", text)
    text = re.sub(r"<.*?>", " ", text)

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    text = re.sub(r"\d+", " ", text)

    text = re.sub(r"\s+", " ", text)

    return text.strip()

print("Cleaning text...")

dataset["content"] = dataset["content"].apply(clean_text)

# =====================================================
# Features & Labels
# =====================================================

X = dataset["content"]

y = dataset["label"]

print("Dataset Ready")
print("=" * 60)
# =====================================================
# Train-Test Split
# =====================================================

print("Splitting dataset...")

X_train, X_test, y_train, y_test = train_test_split(

    X,
    y,

    test_size=0.20,

    random_state=42,

    stratify=y

)

print("Training Samples :", len(X_train))
print("Testing Samples  :", len(X_test))

# =====================================================
# TF-IDF Vectorizer
# =====================================================

print("=" * 60)
print("Building TF-IDF Vectorizer...")
print("=" * 60)

vectorizer = TfidfVectorizer(

    stop_words="english",

    lowercase=True,

    max_features=50000,

    ngram_range=(1, 2),

    min_df=2,

    max_df=0.90,

    sublinear_tf=True

)

X_train_vector = vectorizer.fit_transform(X_train)

X_test_vector = vectorizer.transform(X_test)

print("Vocabulary Size :", len(vectorizer.vocabulary_))

# =====================================================
# Logistic Regression Model
# =====================================================

print("=" * 60)
print("Training Logistic Regression...")
print("=" * 60)

model = LogisticRegression(

    C=2.0,

    solver="liblinear",

    max_iter=3000,

    random_state=42

)

model.fit(

    X_train_vector,

    y_train

)

print("Training Completed Successfully")

# =====================================================
# Prediction
# =====================================================

y_pred = model.predict(

    X_test_vector

)

y_prob = model.predict_proba(

    X_test_vector

)[:, 1]

# =====================================================
# Evaluation
# =====================================================

accuracy = accuracy_score(

    y_test,

    y_pred

)

print("=" * 60)

print(f"Accuracy : {accuracy*100:.2f}%")

print("=" * 60)

print("Classification Report")

print(

    classification_report(

        y_test,

        y_pred,

        target_names=[

            "Fake",

            "Real"

        ]

    )

)
# =====================================================
# Confusion Matrix
# =====================================================

print("=" * 60)
print("Generating Confusion Matrix...")
print("=" * 60)

cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(6, 5))

plt.imshow(cm, cmap="Blues")

plt.title("Confusion Matrix")

plt.colorbar()

classes = ["Fake", "Real"]

ticks = np.arange(len(classes))

plt.xticks(ticks, classes)
plt.yticks(ticks, classes)

plt.xlabel("Predicted Label")
plt.ylabel("True Label")

for i in range(cm.shape[0]):
    for j in range(cm.shape[1]):

        plt.text(
            j,
            i,
            str(cm[i, j]),
            ha="center",
            va="center",
            color="black",
            fontsize=12
        )

plt.tight_layout()

confusion_path = os.path.join(
    REPORT_DIR,
    "confusion_matrix.png"
)

plt.savefig(confusion_path, dpi=300)

plt.close()

print("Saved:", confusion_path)

# =====================================================
# ROC Curve
# =====================================================

print("=" * 60)
print("Generating ROC Curve...")
print("=" * 60)

fpr, tpr, _ = roc_curve(y_test, y_prob)

roc_auc = auc(fpr, tpr)

plt.figure(figsize=(7, 6))

plt.plot(
    fpr,
    tpr,
    linewidth=2,
    label=f"AUC = {roc_auc:.4f}"
)

plt.plot(
    [0, 1],
    [0, 1],
    linestyle="--"
)

plt.xlabel("False Positive Rate")

plt.ylabel("True Positive Rate")

plt.title("ROC Curve")

plt.legend(loc="lower right")

plt.grid(True)

roc_path = os.path.join(
    REPORT_DIR,
    "roc_curve.png"
)

plt.savefig(roc_path, dpi=300)

plt.close()

print("Saved:", roc_path)

# =====================================================
# Accuracy Bar Chart
# =====================================================

plt.figure(figsize=(5, 5))

plt.bar(
    ["Accuracy"],
    [accuracy * 100]
)

plt.ylim(0, 100)

plt.ylabel("Percentage")

plt.title("Model Accuracy")

accuracy_chart = os.path.join(
    REPORT_DIR,
    "accuracy.png"
)

plt.savefig(
    accuracy_chart,
    dpi=300
)

plt.close()

print("Saved:", accuracy_chart)

# =====================================================
# Save Model
# =====================================================

print("=" * 60)
print("Saving Model...")
print("=" * 60)

model_path = os.path.join(
    MODEL_DIR,
    "best_model_Logistic_Regression.joblib"
)

vectorizer_path = os.path.join(
    MODEL_DIR,
    "tfidf_vectorizer.joblib"
)

joblib.dump(
    model,
    model_path
)

joblib.dump(
    vectorizer,
    vectorizer_path
)

print("Model Saved:", model_path)

print("Vectorizer Saved:", vectorizer_path)

# =====================================================
# Save Metrics
# =====================================================

metrics_file = os.path.join(
    REPORT_DIR,
    "model_metrics.txt"
)

with open(metrics_file, "w", encoding="utf-8") as file:

    file.write("=" * 60 + "\n")

    file.write("FAKE NEWS DETECTION MODEL REPORT\n")

    file.write("=" * 60 + "\n\n")

    file.write(f"Training Samples : {len(X_train)}\n")

    file.write(f"Testing Samples  : {len(X_test)}\n\n")

    file.write(f"Accuracy : {accuracy * 100:.2f}%\n\n")

    file.write("Classification Report\n\n")

    file.write(
        classification_report(
            y_test,
            y_pred,
            target_names=["Fake", "Real"]
        )
    )

print("Metrics Saved:", metrics_file)
# =====================================================
# Feature Importance
# =====================================================

print("=" * 60)
print("Analyzing Important Features...")
print("=" * 60)

feature_names = np.array(
    vectorizer.get_feature_names_out()
)

coefficients = model.coef_[0]

# -----------------------------
# Most Real News Words
# -----------------------------

real_indices = np.argsort(coefficients)[-20:]

real_words = feature_names[real_indices]
real_scores = coefficients[real_indices]

# -----------------------------
# Most Fake News Words
# -----------------------------

fake_indices = np.argsort(coefficients)[:20]

fake_words = feature_names[fake_indices]
fake_scores = coefficients[fake_indices]

# =====================================================
# Plot Feature Importance
# =====================================================

plt.figure(figsize=(12,8))

plt.barh(
    fake_words,
    np.abs(fake_scores),
    label="Fake News Words"
)

plt.barh(
    real_words,
    real_scores,
    label="Real News Words"
)

plt.xlabel("Importance")

plt.title("Top Important Features")

plt.legend()

feature_plot = os.path.join(
    REPORT_DIR,
    "feature_importance.png"
)

plt.tight_layout()

plt.savefig(
    feature_plot,
    dpi=300
)

plt.close()

print("Saved:", feature_plot)

# =====================================================
# Save Top Keywords
# =====================================================

keywords_file = os.path.join(
    REPORT_DIR,
    "top_keywords.txt"
)

with open(
    keywords_file,
    "w",
    encoding="utf-8"
) as file:

    file.write("=" * 60 + "\n")
    file.write("TOP REAL NEWS WORDS\n")
    file.write("=" * 60 + "\n\n")

    for word, score in zip(real_words, real_scores):

        file.write(
            f"{word:<25} {score:.4f}\n"
        )

    file.write("\n\n")

    file.write("=" * 60 + "\n")
    file.write("TOP FAKE NEWS WORDS\n")
    file.write("=" * 60 + "\n\n")

    for word, score in zip(fake_words, fake_scores):

        file.write(
            f"{word:<25} {score:.4f}\n"
        )

print("Saved:", keywords_file)

# =====================================================
# Final Summary
# =====================================================

print("\n")
print("=" * 60)
print("TRAINING COMPLETED SUCCESSFULLY")
print("=" * 60)

print(f"Training Samples : {len(X_train)}")
print(f"Testing Samples  : {len(X_test)}")
print(f"Vocabulary Size  : {len(feature_names)}")
print(f"Accuracy         : {accuracy*100:.2f}%")
print(f"ROC AUC          : {roc_auc:.4f}")

print("\nGenerated Files:")

print("✔ best_model_Logistic_Regression.joblib")
print("✔ tfidf_vectorizer.joblib")
print("✔ confusion_matrix.png")
print("✔ roc_curve.png")
print("✔ accuracy.png")
print("✔ feature_importance.png")
print("✔ model_metrics.txt")
print("✔ top_keywords.txt")

print("\nProject is Ready.")

print("=" * 60)