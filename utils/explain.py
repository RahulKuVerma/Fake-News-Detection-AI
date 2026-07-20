"""
explain.py
---------------------------------------
Explainable AI Module

Generates:

✔ Human readable explanation
✔ Risk description
✔ Suggestions
✔ Fact-check recommendations

"""



def get_recommendations(prediction):

    prediction = prediction.lower()

    if prediction == "fake":

        return [

            "Verify this news on trusted news websites.",

            "Check the publication date.",

            "Look for the same news from multiple sources.",

            "Visit official government websites if applicable.",

            "Avoid sharing before verification."

        ]

    return [

        "News appears more reliable.",

        "Still verify important claims.",

        "Cross-check with official sources.",

        "Read the complete article instead of only the headline."

    ]


# -----------------------------------------------------


def explain_prediction(prediction,
                       confidence,
                       language,
                       category):

    prediction = prediction.lower()

    confidence = float(confidence)

    explanation = []


    # ------------------------------------------
    # Fake News
    # ------------------------------------------

    if prediction == "fake":

        explanation.append(

            "The AI model found patterns commonly associated "
            "with misleading or fake news."

        )

        if confidence >= 90:

            explanation.append(

                "The prediction confidence is extremely high."

            )

        elif confidence >= 75:

            explanation.append(

                "The prediction confidence is high."

            )

        else:

            explanation.append(

                "Confidence is moderate. Manual verification is recommended."

            )


    # ------------------------------------------
    # Real News
    # ------------------------------------------

    else:

        explanation.append(

            "The language resembles articles usually found in genuine news."

        )

        if confidence >= 90:

            explanation.append(

                "The AI is highly confident."

            )

        elif confidence >= 75:

            explanation.append(

                "The prediction confidence is good."

            )

        else:

            explanation.append(

                "Confidence is moderate."

            )


    explanation.append(

        f"Detected Language : {language}"

    )

    explanation.append(

        f"Predicted Category : {category}"

    )

    return explanation


# -----------------------------------------------------


def confidence_description(confidence):

    confidence = float(confidence)

    if confidence >= 95:

        return "Very High"

    elif confidence >= 85:

        return "High"

    elif confidence >= 70:

        return "Medium"

    elif confidence >= 50:

        return "Low"

    return "Very Low"


# -----------------------------------------------------


def risk_description(risk):

    risk = risk.lower()

    if risk == "high":

        return (

            "The prediction is considered highly reliable. "

            "However, always verify from trusted sources."

        )

    elif risk == "medium":

        return (

            "Prediction confidence is moderate."

        )

    return (

        "Prediction confidence is low."

    )


# -----------------------------------------------------


def fact_check_links():

    return [

        {

            "name": "PIB Fact Check",

            "url": "https://factcheck.pib.gov.in"

        },

        {

            "name": "Alt News",

            "url": "https://www.altnews.in"

        },

        {

            "name": "Boom Live",

            "url": "https://www.boomlive.in"

        },

        {

            "name": "Factly",

            "url": "https://factly.in"

        }

    ]


# -----------------------------------------------------


def generate_response(prediction,
                      confidence,
                      risk,
                      language,
                      category):

    return {

        "prediction": prediction,

        "confidence": confidence,

        "confidence_level": confidence_description(confidence),

        "risk": risk,

        "risk_description": risk_description(risk),

        "language": language,

        "category": category,

        "recommendations": get_recommendations(prediction),

        "explanation": explain_prediction(

            prediction,

            confidence,

            language,

            category

        ),

        "fact_check": fact_check_links()

    }


# -----------------------------------------------------

if __name__ == "__main__":

    data = generate_response(

        prediction="Fake",

        confidence=92.8,

        risk="High",

        language="English",

        category="Politics"

    )

    from pprint import pprint

    pprint(data)