from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import json
import os

app = Flask(__name__)

model = joblib.load("model/hdi_model.joblib")
encoder = joblib.load("model/label_encoder.joblib")

METRICS_PATH = "model/metrics.json"
metrics = {}
if os.path.exists(METRICS_PATH):
    with open(METRICS_PATH) as f:
        metrics = json.load(f)

FEATURES = ["life_expectancy", "mean_schooling", "expected_schooling", "gni_per_capita"]

EXPLANATIONS = {
    "Very High": "Excellent performance in education, health, and income — among the world's most developed nations.",
    "High": "Strong education and income levels, performing well overall but below the top tier.",
    "Medium": "Moderate development, with room to grow in education, health, or income.",
    "Low": "Significant challenges across education, health, and income indicators."
}

# Illustrative reference values for demo purposes (approximate, not official UNDP figures)
SAMPLE_COUNTRIES = {
    "Norway":       {"life_expectancy": 83.2, "mean_schooling": 13.0, "expected_schooling": 18.2, "gni_per_capita": 66000},
    "Switzerland":  {"life_expectancy": 84.0, "mean_schooling": 13.9, "expected_schooling": 16.5, "gni_per_capita": 69000},
    "United States":{"life_expectancy": 77.5, "mean_schooling": 13.7, "expected_schooling": 16.3, "gni_per_capita": 64000},
    "Brazil":       {"life_expectancy": 75.5, "mean_schooling": 8.0,  "expected_schooling": 15.2, "gni_per_capita": 14000},
    "India":        {"life_expectancy": 70.2, "mean_schooling": 6.7,  "expected_schooling": 12.0, "gni_per_capita": 6600},
    "Nigeria":      {"life_expectancy": 55.0, "mean_schooling": 6.7,  "expected_schooling": 10.0, "gni_per_capita": 4900},
    "Chad":         {"life_expectancy": 53.0, "mean_schooling": 2.5,  "expected_schooling": 8.0,  "gni_per_capita": 1500},
}

def run_prediction(data):
    input_data = np.array([[
        data["life_expectancy"],
        data["mean_schooling"],
        data["expected_schooling"],
        data["gni_per_capita"]
    ]])
    pred_encoded = model.predict(input_data)[0]
    label = encoder.inverse_transform([pred_encoded])[0]
    return {
        "prediction": label,
        "explanation": EXPLANATIONS.get(label, ""),
    }

@app.route("/")
def home():
    return render_template("index.html", metrics=metrics)

@app.route("/predict")
def predict_page():
    return render_template(
        "predict.html",
        sample_countries=list(SAMPLE_COUNTRIES.keys()),
        feature_importances=metrics.get("feature_importances", {})
    )

@app.route("/api/predict", methods=["POST"])
def api_predict():
    try:
        payload = request.get_json()
        data = {f: float(payload.get(f)) for f in FEATURES}
        result = run_prediction(data)
        return jsonify({"success": True, **result})
    except (TypeError, ValueError):
        return jsonify({"success": False, "error": "Please enter valid numeric values in all fields."})

@app.route("/api/sample/<country>")
def api_sample(country):
    if country in SAMPLE_COUNTRIES:
        return jsonify({"success": True, "data": SAMPLE_COUNTRIES[country]})
    return jsonify({"success": False, "error": "Country not found."})

@app.route("/api/compare", methods=["POST"])
def api_compare():
    try:
        payload = request.get_json()
        country_a = payload.get("country_a")
        country_b = payload.get("country_b")

        if country_a not in SAMPLE_COUNTRIES or country_b not in SAMPLE_COUNTRIES:
            return jsonify({"success": False, "error": "Please select two valid countries."})

        result_a = run_prediction(SAMPLE_COUNTRIES[country_a])
        result_b = run_prediction(SAMPLE_COUNTRIES[country_b])

        return jsonify({
            "success": True,
            "country_a": {"name": country_a, **SAMPLE_COUNTRIES[country_a], **result_a},
            "country_b": {"name": country_b, **SAMPLE_COUNTRIES[country_b], **result_b},
        })
    except Exception:
        return jsonify({"success": False, "error": "Something went wrong comparing these countries."})

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)