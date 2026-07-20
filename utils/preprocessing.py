"""
preprocessing.py
----------------
Handles text preprocessing for Fake News Detection.

Supports:
- English
- Hindi (Unicode safe)
- URLs
- Emails
- HTML tags
- Emojis
- Hashtags
- Mentions
- Extra spaces
"""

import re
import string


class TextPreprocessor:

    def __init__(self):

        self.url_pattern = re.compile(r"https?://\S+|www\.\S+")

        self.email_pattern = re.compile(
            r"\S+@\S+\.\S+"
        )

        self.html_pattern = re.compile(
            r"<.*?>"
        )

        self.number_pattern = re.compile(
            r"\d+"
        )

        self.space_pattern = re.compile(
            r"\s+"
        )

        # Unicode Emoji
        self.emoji_pattern = re.compile(
            "["
            u"\U0001F600-\U0001F64F"
            u"\U0001F300-\U0001F5FF"
            u"\U0001F680-\U0001F6FF"
            u"\U0001F700-\U0001F77F"
            u"\U0001F780-\U0001F7FF"
            u"\U0001F800-\U0001F8FF"
            u"\U0001F900-\U0001F9FF"
            u"\U0001FA00-\U0001FAFF"
            u"\U00002702-\U000027B0"
            "]+",
            flags=re.UNICODE
        )

    # -----------------------------------------
    # Remove URLs
    # -----------------------------------------

    def remove_urls(self, text):

        return self.url_pattern.sub(" ", text)

    # -----------------------------------------
    # Remove Emails
    # -----------------------------------------

    def remove_emails(self, text):

        return self.email_pattern.sub(" ", text)

    # -----------------------------------------
    # Remove HTML
    # -----------------------------------------

    def remove_html(self, text):

        return self.html_pattern.sub(" ", text)

    # -----------------------------------------
    # Remove Emojis
    # -----------------------------------------

    def remove_emojis(self, text):

        return self.emoji_pattern.sub("", text)

    # -----------------------------------------
    # Remove Mentions
    # -----------------------------------------

    def remove_mentions(self, text):

        return re.sub(r"@\w+", " ", text)

    # -----------------------------------------
    # Remove Hashtags
    # Keep the word after #
    # -----------------------------------------

    def remove_hashtags(self, text):

        return text.replace("#", "")

    # -----------------------------------------
    # Remove Numbers
    # -----------------------------------------

    def remove_numbers(self, text):

        return self.number_pattern.sub(" ", text)

    # -----------------------------------------
    # Remove English punctuation
    # Hindi characters remain intact.
    # -----------------------------------------

    def remove_punctuation(self, text):

        return text.translate(
            str.maketrans(
                "",
                "",
                string.punctuation
            )
        )

    # -----------------------------------------
    # Lowercase English only
    # Hindi is unaffected.
    # -----------------------------------------

    def lowercase(self, text):

        return text.lower()

    # -----------------------------------------
    # Remove Extra Spaces
    # -----------------------------------------

    def remove_extra_spaces(self, text):

        return self.space_pattern.sub(
            " ",
            text
        ).strip()

    # -----------------------------------------
    # Complete Cleaning Pipeline
    # -----------------------------------------

    def clean(self, text):

        text = str(text)

        text = self.lowercase(text)

        text = self.remove_urls(text)

        text = self.remove_emails(text)

        text = self.remove_html(text)

        text = self.remove_mentions(text)

        text = self.remove_hashtags(text)

        text = self.remove_numbers(text)

        text = self.remove_emojis(text)

        text = self.remove_punctuation(text)

        text = self.remove_extra_spaces(text)

        return text


# -----------------------------------------
# Global object
# -----------------------------------------

preprocessor = TextPreprocessor()