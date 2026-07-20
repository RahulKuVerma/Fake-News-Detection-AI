"""
Common Constants
----------------
This file stores reusable constant values
used throughout the project.
"""

# ==========================================================
# Prediction Labels
# ==========================================================

REAL = "Real"

FAKE = "Fake"

# ==========================================================
# Risk Levels
# ==========================================================

LOW = "Low"

MEDIUM = "Medium"

HIGH = "High"

# ==========================================================
# Confidence Levels
# ==========================================================

LOW_CONFIDENCE = "Low"

MEDIUM_CONFIDENCE = "Medium"

HIGH_CONFIDENCE = "High"

# ==========================================================
# Languages
# ==========================================================

ENGLISH = "English"

HINDI = "Hindi"

# ==========================================================
# API Responses
# ==========================================================

SUCCESS = True

FAILED = False

# ==========================================================
# Default Messages
# ==========================================================

EMPTY_TEXT = "Please enter article text."

INVALID_JSON = "Invalid JSON."

MODEL_NOT_FOUND = "Model not loaded."

SERVER_ERROR = "Internal server error."

NOT_SUPPORTED = "Language is not supported."

PAGE_NOT_FOUND = "Page not found."

# ==========================================================
# Fact Check Websites
# ==========================================================

FACT_CHECK_SITES = [

    {
        "name": "PIB Fact Check",
        "url": "https://factcheck.pib.gov.in"
    },

    {
        "name": "Alt News",
        "url": "https://www.altnews.in"
    },

    {
        "name": "BOOM Live",
        "url": "https://www.boomlive.in"
    }

]

# ==========================================================
# Colors
# ==========================================================

REAL_COLOR = "#16a34a"

FAKE_COLOR = "#dc2626"

PRIMARY_COLOR = "#2563eb"

WARNING_COLOR = "#f59e0b"

# ==========================================================
# Version
# ==========================================================

APP_NAME = "Fake News Detection AI"

VERSION = "2.0"