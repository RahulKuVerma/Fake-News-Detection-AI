import unittest
import json
import sys
import os

# ---------------------------------------------------------
# Add Project Root to Python Path
# ---------------------------------------------------------

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

PROJECT_ROOT = os.path.dirname(CURRENT_DIR)

sys.path.insert(0, PROJECT_ROOT)

# ---------------------------------------------------------
# Import Flask App
# ---------------------------------------------------------

from app import app

# ---------------------------------------------------------
# API Test Class
# ---------------------------------------------------------

class FakeNewsAPITest(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        app.testing = True

        cls.client = app.test_client()

    # -------------------------------------------------
    # Home Page
    # -------------------------------------------------

    def test_home_page(self):

        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)

    # -------------------------------------------------
    # Health API
    # -------------------------------------------------

    def test_health_api(self):

        response = self.client.get("/health")

        self.assertEqual(response.status_code, 200)

        data = json.loads(response.data)

        self.assertIn("status", data)

        self.assertIn("model_loaded", data)

    # -------------------------------------------------
    # About API
    # -------------------------------------------------

    def test_about_api(self):

        response = self.client.get("/about")

        self.assertEqual(response.status_code, 200)

        data = json.loads(response.data)

        self.assertIn("Project", data)

        self.assertIn("Version", data)

    # -------------------------------------------------
    # Empty Request
    # -------------------------------------------------

    def test_empty_news(self):

        response = self.client.post(

            "/predict",

            json={

                "text":""

            }

        )

        self.assertEqual(response.status_code,400)

    # -------------------------------------------------
    # Small News
    # -------------------------------------------------

    def test_small_news(self):

        response=self.client.post(

            "/predict",

            json={

                "text":"This is fake"

            }

        )

        self.assertEqual(response.status_code,400)

    # -------------------------------------------------
    # Real News Sample
    # -------------------------------------------------

    def test_real_news(self):

        article="""
        The Government today announced a new education
        policy aimed at improving digital learning
        infrastructure across the country.
        """

        response=self.client.post(

            "/predict",

            json={

                "text":article

            }

        )

        self.assertEqual(response.status_code,200)

        data=json.loads(response.data)

        self.assertIn("prediction",data)

        self.assertIn("confidence",data)

    # -------------------------------------------------
    # Fake News Sample
    # -------------------------------------------------

    def test_fake_news(self):

        article="""
        Scientists confirmed that drinking ten litres
        of soft drinks every day makes people live
        for two hundred years.
        """

        response=self.client.post(

            "/predict",

            json={

                "text":article

            }

        )

        self.assertEqual(response.status_code,200)

        data=json.loads(response.data)

        self.assertIn("prediction",data)

    # -------------------------------------------------
    # Hindi News
    # -------------------------------------------------

    def test_hindi_news(self):

        article="""
        भारत सरकार ने नई शिक्षा नीति लागू की है
        जिससे विद्यार्थियों को नई तकनीक सीखने का
        अवसर मिलेगा।
        """

        response=self.client.post(

            "/predict",

            json={

                "text":article

            }

        )

        self.assertIn(

            response.status_code,

            [

                200,

                400

            ]

        )

    # -------------------------------------------------
    # Invalid JSON
    # -------------------------------------------------

    def test_invalid_json(self):

        response=self.client.post(

            "/predict",

            data="abc",

            content_type="application/json"

        )

        self.assertIn(

            response.status_code,

            [

                400,

                500

            ]

        )

    # -------------------------------------------------
    # Unknown Route
    # -------------------------------------------------

    def test_404(self):

        response=self.client.get("/xyz")

        self.assertEqual(

            response.status_code,

            404

        )

# ---------------------------------------------------------
# Main
# ---------------------------------------------------------

if __name__=="__main__":

    unittest.main(verbosity=2)