"""
categories.py
------------------------------------
News Category Detection

Categories:
- Politics
- Sports
- Business
- Technology
- Health
- Entertainment
- Science
- Crime
- General
"""

import re

CATEGORY_KEYWORDS = {

    "Politics": [
        "government", "minister", "parliament", "election",
        "president", "prime minister", "cm", "mla", "mp",
        "bjp", "congress", "vote", "voting", "policy",
        "cabinet", "rajya sabha", "lok sabha",

        # Hindi
        "सरकार", "मंत्री", "चुनाव", "प्रधानमंत्री",
        "मुख्यमंत्री", "संसद", "वोट", "विधानसभा"
    ],

    "Sports": [
        "cricket", "football", "ipl", "fifa",
        "match", "tournament", "goal", "player",
        "virat", "rohit", "dhoni", "kohli",
        "olympics", "world cup", "bat", "ball",

        # Hindi
        "क्रिकेट", "फुटबॉल", "खिलाड़ी",
        "मैच", "विश्व कप", "ओलंपिक"
    ],

    "Business": [
        "stock", "market", "share", "nifty",
        "sensex", "economy", "bank", "finance",
        "investment", "profit", "loss", "company",
        "startup", "inflation", "gdp",

        # Hindi
        "बाजार", "शेयर", "अर्थव्यवस्था",
        "बैंक", "निवेश", "कंपनी"
    ],

    "Technology": [
        "ai", "artificial intelligence",
        "chatgpt", "google", "microsoft",
        "apple", "android", "iphone",
        "software", "hardware", "computer",
        "internet", "cyber", "robot",
        "machine learning", "deep learning",

        # Hindi
        "तकनीक", "कंप्यूटर",
        "इंटरनेट", "सॉफ्टवेयर"
    ],

    "Health": [
        "doctor", "hospital", "covid",
        "virus", "vaccine", "disease",
        "medicine", "health", "patient",
        "medical", "treatment",

        # Hindi
        "स्वास्थ्य", "अस्पताल",
        "डॉक्टर", "वैक्सीन",
        "रोग", "दवा"
    ],

    "Entertainment": [
        "movie", "film", "actor",
        "actress", "bollywood",
        "hollywood", "music", "song",
        "celebrity", "web series",

        # Hindi
        "फिल्म", "अभिनेता",
        "अभिनेत्री", "संगीत",
        "बॉलीवुड"
    ],

    "Science": [
        "isro", "nasa", "rocket",
        "satellite", "space",
        "planet", "moon", "mars",
        "research", "scientist",

        # Hindi
        "इसरो", "अंतरिक्ष",
        "उपग्रह", "वैज्ञानिक"
    ],

    "Crime": [
        "murder", "police", "crime",
        "arrest", "court", "judge",
        "fraud", "theft", "attack",
        "terrorist", "investigation",

        # Hindi
        "हत्या", "पुलिस",
        "अदालत", "गिरफ्तार",
        "अपराध"
    ]
}


def predict_category(text):

    if not text:
        return "General"

    text = text.lower()

    scores = {}

    for category, keywords in CATEGORY_KEYWORDS.items():

        scores[category] = 0

        for keyword in keywords:

            if keyword.lower() in text:

                scores[category] += 1

    best_category = max(scores, key=scores.get)

    if scores[best_category] == 0:
        return "General"

    return best_category


# -----------------------------------------
# Testing
# -----------------------------------------

if __name__ == "__main__":

    samples = [

        "India won the cricket world cup yesterday.",

        "Government announced a new education policy.",

        "NASA launched a new satellite.",

        "Apple launches new AI powered iPhone.",

        "Doctors developed a new vaccine.",

        "Bollywood actor announces a new movie.",

        "Police arrested the accused in murder case."

    ]

    for news in samples:

        print("------------------------------------")
        print(news)
        print("Category :", predict_category(news))