import unittest
import sys
import os

# -------------------------------------------------------
# Add Project Root
# -------------------------------------------------------

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

PROJECT_ROOT = os.path.dirname(CURRENT_DIR)

sys.path.insert(0, PROJECT_ROOT)

# -------------------------------------------------------
# Import Predictor
# -------------------------------------------------------

from utils.predictor import FakeNewsPredictor

# -------------------------------------------------------
# Test Class
# -------------------------------------------------------

class PredictorTest(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        cls.predictor = FakeNewsPredictor()

    # ---------------------------------------------------
    # Model Loaded
    # ---------------------------------------------------

    def test_model_loaded(self):

        self.assertIsNotNone(self.predictor.model)

        self.assertIsNotNone(self.predictor.vectorizer)

    # ---------------------------------------------------
    # Clean Text
    # ---------------------------------------------------

    def test_clean_text(self):

        text = "Hello!!! Visit https://google.com TODAY."

        cleaned = self.predictor.clean_text(text)

        self.assertIsInstance(cleaned, str)

        self.assertNotIn("https", cleaned)

        self.assertNotIn("!", cleaned)

    # ---------------------------------------------------
    # English Prediction
    # ---------------------------------------------------

    def test_prediction(self):

        article = """
        The Reserve Bank of India today announced
        a new policy to support digital payments
        and improve financial inclusion.
        """

        result = self.predictor.predict(article)

        self.assertIn(

            result["prediction"],

            [

                "Real",

                "Fake"

            ]

        )

        self.assertGreaterEqual(

            result["confidence"],

            0

        )

        self.assertLessEqual(

            result["confidence"],

            100

        )

    # ---------------------------------------------------
    # Fake News Sample
    # ---------------------------------------------------

    def test_fake_prediction(self):

        article = """
        Scientists proved that eating only chocolate
        makes humans immortal.
        """

        result = self.predictor.predict(article)

        self.assertIn(

            result["prediction"],

            [

                "Real",

                "Fake"

            ]

        )

    # ---------------------------------------------------
    # Empty Text
    # ---------------------------------------------------

    def test_empty_prediction(self):

        result = self.predictor.predict("")

        self.assertIn(

            result["prediction"],

            [

                "Real",

                "Fake"

            ]

        )

    # ---------------------------------------------------
    # Long Article
    # ---------------------------------------------------

    def test_long_article(self):

        article = "Government announced a policy. " * 500

        result = self.predictor.predict(article)

        self.assertIn(

            "prediction",

            result

        )

    # ---------------------------------------------------
    # Confidence
    # ---------------------------------------------------

    def test_confidence(self):

        article = """
        India launched a new satellite
        for weather forecasting.
        """

        result = self.predictor.predict(article)

        self.assertTrue(

            isinstance(

                result["confidence"],

                float

            )

            or

            isinstance(

                result["confidence"],

                int

            )

        )

    # ---------------------------------------------------
    # Risk Level
    # ---------------------------------------------------

    def test_risk(self):

        risk = self.predictor.get_risk(95)

        self.assertEqual(

            risk,

            "High"

        )

        risk = self.predictor.get_risk(80)

        self.assertEqual(

            risk,

            "Medium"

        )

        risk = self.predictor.get_risk(60)

        self.assertEqual(

            risk,

            "Low"

        )

    # ---------------------------------------------------
    # Keywords
    # ---------------------------------------------------

    def test_keywords(self):

        article = """
        Government announced a new education policy.
        """

        cleaned = self.predictor.clean_text(article)

        vector = self.predictor.vectorizer.transform([cleaned])

        keywords = self.predictor.get_keywords(vector)

        self.assertIsInstance(

            keywords,

            list

        )

    # ---------------------------------------------------
    # Prediction Keys
    # ---------------------------------------------------

    def test_output_keys(self):

        article = """
        Microsoft announced a new AI tool today.
        """

        result = self.predictor.predict(article)

        self.assertIn(

            "prediction",

            result

        )

        self.assertIn(

            "confidence",

            result

        )

        self.assertIn(

            "risk",

            result

        )

        self.assertIn(

            "keywords",

            result

        )

# -------------------------------------------------------
# Main
# -------------------------------------------------------

if __name__ == "__main__":

    unittest.main(verbosity=2)