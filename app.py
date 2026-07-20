import os
import time
import logging
from flask import Flask, render_template, request, jsonify

from utils.predictor import FakeNewsPredictor
from utils.language import detect_language, is_supported
from utils.categories import predict_category
from utils.explain import generate_response

# -------------------------------------------------------
# Flask App
# -------------------------------------------------------

app = Flask(__name__)

# -------------------------------------------------------
# Logging
# -------------------------------------------------------

if not os.path.exists("logs"):
    os.makedirs("logs")

logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

# -------------------------------------------------------
# Load ML Model
# -------------------------------------------------------

try:
    predictor = FakeNewsPredictor()
    MODEL_READY = True
    print("✓ Model Loaded Successfully")
except Exception as e:
    MODEL_READY = False
    print(f"Model Loading Error: {e}")

# -------------------------------------------------------
# Home Page
# -------------------------------------------------------

@app.route("/")
def home():
    return render_template("index.html")


# -------------------------------------------------------
# Health Check
# -------------------------------------------------------

@app.route("/health")
def health():

    return jsonify({
        "status": "running",
        "model_loaded": MODEL_READY
    })


# -------------------------------------------------------
# Prediction API
# -------------------------------------------------------

@app.route("/predict", methods=["POST"])
def predict():

    start = time.time()

    if not MODEL_READY:
        return jsonify({
            "success": False,
            "message": "Model not loaded."
        }), 500

    try:

        data = request.get_json()

        if not data:
            return jsonify({
                "success": False,
                "message": "Invalid JSON."
            }), 400

        article = data.get("text", "").strip()

        if article == "":
            return jsonify({
                "success": False,
                "message": "Please enter article text."
            }), 400

        if len(article.split()) < 8:
            return jsonify({
                "success": False,
                "message": "Please enter at least 8 words."
            }), 400

        # --------------------------------------------
        # Language Detection
        # --------------------------------------------

        language = detect_language(article)

        if not is_supported(language):
            return jsonify({
                "success": False,
                "message": f"{language} language is not supported yet."
            }), 400

        # --------------------------------------------
        # Category Prediction
        # --------------------------------------------

        category = predict_category(article)

        # --------------------------------------------
        # Fake News Prediction
        # --------------------------------------------

        result = predictor.predict(article)

        processing = round(time.time() - start, 3)

        # --------------------------------------------
        # Logging
        # --------------------------------------------

        logging.info(
            f'Prediction={result["prediction"]}, '
            f'Confidence={result["confidence"]}%, '
            f'Language={language}, '
            f'Time={processing}s'
        )

        # --------------------------------------------
        # Generate Response
        # --------------------------------------------

        response = generate_response(
            prediction=result["prediction"],
            confidence=result["confidence"],
            risk=result["risk"],
            language=language,
            category=category
        )

        response["keywords"] = result["keywords"]
        response["processing_time"] = processing
        response["success"] = True

        return jsonify(response)

    except Exception as e:

        logging.exception("Prediction Error")

        return jsonify({
            "success": False,
            "message": str(e)
        }), 500


# -------------------------------------------------------
# About API
# -------------------------------------------------------

@app.route("/about")
def about():

    return jsonify({

        "Project": "Fake News Detection AI",

        "Version": "2.0",

        "Framework": "Flask",

        "Model": "TF-IDF + Logistic Regression",

        "Languages": [
            "English",
            "Hindi"
        ]

    })


# -------------------------------------------------------
# Error Handling
# -------------------------------------------------------

@app.errorhandler(404)
def page_not_found(e):

    return jsonify({

        "success": False,

        "message": "Page not found."

    }), 404


@app.errorhandler(500)
def server_error(e):

    return jsonify({

        "success": False,

        "message": "Internal server error."

    }), 500


# -------------------------------------------------------
# Run Application
# -------------------------------------------------------
if __name__ == "__main__":
    print("Starting Flask Server...")

    app.run(
        host="127.0.0.1",
        port=8000,
        debug=False,
        use_reloader=False
    )