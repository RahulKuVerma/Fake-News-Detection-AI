from langdetect import detect, DetectorFactory

# Make language detection deterministic
DetectorFactory.seed = 0

SUPPORTED_LANGUAGES = {
    "en": "English",
    "hi": "Hindi"
}


def detect_language(text):
    """
    Detect language of input text.
    Returns 'English', 'Hindi', or 'Unknown'.
    """
    try:
        lang = detect(text)

        if lang in SUPPORTED_LANGUAGES:
            return SUPPORTED_LANGUAGES[lang]

        return "Unknown"

    except Exception:
        return "Unknown"


def is_supported(language):
    """
    Check whether the detected language is supported.
    """
    return language in ["English", "Hindi"]