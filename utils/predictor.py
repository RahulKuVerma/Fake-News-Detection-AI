import os
import joblib
import numpy as np

from utils.preprocessing import preprocessor
from utils.config import MODEL_PATH, VECTORIZER_PATH
from utils.constants import REAL, FAKE


class FakeNewsPredictor:

    def __init__(self):

        # --------------------------------------------------
        # Model Paths
        # --------------------------------------------------

        self.model_path = MODEL_PATH
        self.vectorizer_path = VECTORIZER_PATH

        # --------------------------------------------------
        # Check Files
        # --------------------------------------------------

        if not os.path.exists(self.model_path):
            raise FileNotFoundError(
                f"Model not found: {self.model_path}"
            )

        if not os.path.exists(self.vectorizer_path):
            raise FileNotFoundError(
                f"Vectorizer not found: {self.vectorizer_path}"
            )

        # --------------------------------------------------
        # Load Model
        # --------------------------------------------------

        self.model = joblib.load(self.model_path)
        self.vectorizer = joblib.load(self.vectorizer_path)

        self.has_probability = hasattr(
            self.model,
            "predict_proba"
        )

        self.has_coefficients = hasattr(
            self.model,
            "coef_"
        )

    # --------------------------------------------------
    # Clean Text
    # --------------------------------------------------

    def clean_text(self, text):
        return preprocessor.clean(text)

    # --------------------------------------------------
    # Risk Level
    # --------------------------------------------------

    def get_risk(self, confidence):

        if confidence >= 90:
            return "High"

        elif confidence >= 75:
            return "Medium"

        return "Low"

    # --------------------------------------------------
    # Important Keywords
    # --------------------------------------------------

    def get_keywords(self, vector):

        if not self.has_coefficients:
            return []

        feature_names = np.array(
            self.vectorizer.get_feature_names_out()
        )

        coefficients = self.model.coef_[0]

        non_zero = vector.nonzero()[1]

        words = []

        for index in non_zero:

            importance = abs(
                vector[0, index] * coefficients[index]
            )

            words.append(
                (
                    feature_names[index],
                    float(importance)
                )
            )

        words.sort(
            key=lambda x: x[1],
            reverse=True
        )

        return [
            word
            for word, score in words[:10]
        ]

    # --------------------------------------------------
    # Prediction
    # --------------------------------------------------

    def predict(self, article):

        cleaned = preprocessor.clean(article)

        vector = self.vectorizer.transform(
            [cleaned]
        )

        prediction = self.model.predict(vector)[0]

        # Works for both numeric and string labels
        if str(prediction).upper() in ["1", "REAL"]:
            label = REAL
        else:
            label = FAKE

        confidence = 50.0

        if self.has_probability:

            probability = self.model.predict_proba(vector)[0]

            confidence = round(
                float(np.max(probability)) * 100,
                2
            )

        keywords = self.get_keywords(vector)

        risk = self.get_risk(confidence)

        return {

            "prediction": label,

            "confidence": confidence,

            "risk": risk,

            "keywords": keywords

        }


# --------------------------------------------------
# Testing
# --------------------------------------------------

if __name__ == "__main__":

    predictor = FakeNewsPredictor()

    article = """
    India successfully launched a new communication satellite
    from Sriharikota today.
    """

    result = predictor.predict(article)

    print(result)