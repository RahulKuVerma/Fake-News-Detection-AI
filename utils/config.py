"""
Application Configuration
-------------------------
This file stores configurable values used throughout
the Fake News Detection project.
"""

import os

# ==========================================================
# Base Directory
# ==========================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ==========================================================
# Model Paths
# ==========================================================

MODEL_DIR = os.path.join(BASE_DIR, "model")

MODEL_PATH = os.path.join(
    MODEL_DIR,
    "best_model_Logistic_Regression.joblib"
)

VECTORIZER_PATH = os.path.join(
    MODEL_DIR,
    "tfidf_vectorizer.joblib"
)

MODEL_INFO_PATH = os.path.join(
    MODEL_DIR,
    "model_info.json"
)

# ==========================================================
# Dataset
# ==========================================================

DATASET_DIR = os.path.join(BASE_DIR, "dataset")

FAKE_DATASET = os.path.join(
    DATASET_DIR,
    "Fake.csv"
)

REAL_DATASET = os.path.join(
    DATASET_DIR,
    "True.csv"
)

# ==========================================================
# Logs
# ==========================================================

LOG_DIR = os.path.join(BASE_DIR, "logs")

LOG_FILE = os.path.join(
    LOG_DIR,
    "app.log"
)

# ==========================================================
# Reports
# ==========================================================

REPORT_DIR = os.path.join(BASE_DIR, "reports")

# ==========================================================
# Prediction Settings
# ==========================================================

MIN_WORDS = 8

MAX_WORDS = 5000

MIN_CONFIDENCE = 50

# ==========================================================
# Supported Languages
# ==========================================================

SUPPORTED_LANGUAGES = [

    "English",

    "Hindi"

]

# ==========================================================
# Categories
# ==========================================================

CATEGORIES = [

    "Politics",

    "Business",

    "Sports",

    "Technology",

    "Health",

    "Entertainment",

    "Education",

    "Science",

    "World",

    "General"

]

# ==========================================================
# Flask
# ==========================================================

HOST = "127.0.0.1"
PORT = 8000
DEBUG = False