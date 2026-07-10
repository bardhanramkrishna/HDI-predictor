# Human Development Index (HDI) Predictor

A simple, clean machine learning web app that predicts a country's HDI category — **Very High**, **High**, **Medium**, or **Low** — based on key development indicators, using a Decision Tree Classifier trained on the official UNDP Human Development Report dataset.

**Live Demo:** [https://hdi-predictor-qhga.onrender.com](https://hdi-predictor-qhga.onrender.com)

> Note: hosted on Render's free tier — the app may take 30–50 seconds to wake up if it's been idle.

---

## Overview

The Human Development Index (HDI) is a measure created by the United Nations to rank countries based on health, education, and standard of living. This project uses a Decision Tree Classifier to estimate which HDI tier a country would likely fall into, given four core indicators:

- Life Expectancy at Birth
- Mean Years of Schooling
- Expected Years of Schooling
- Gross National Income (GNI) per Capita

It's built as a learning/portfolio project — intentionally simple, not an enterprise-grade system.

---

## Features

- **Predict Page** — enter indicators manually, or load a reference country's approximate values
- **Compare Tool** — compare two countries side-by-side and see their predicted HDI categories
- **Feature Importance** — see which indicator most influenced a given prediction
- **Dashboard** — visual overview of the dataset (HDI distribution, top 10 countries, category counts, average HDI by year)
- Real accuracy and dataset size pulled directly from the trained model, not hardcoded

---

## Tech Stack

**Frontend:** HTML, CSS, JavaScript
**Backend:** Python, Flask
**Machine Learning:** Pandas, NumPy, Scikit-learn, Joblib
**Visualization:** Matplotlib
**Deployment:** Render (Gunicorn WSGI server)
**Dataset:** [UNDP Human Development Reports](https://hdr.undp.org/data-center) — official composite indices time series (1990–2023)

---

## Machine Learning Model

- **Algorithm:** Decision Tree Classifier
- **Target:** HDI Category (Very High / High / Medium / Low)
- **Split:** 80% train / 20% test
- **Evaluation:** Accuracy, Confusion Matrix, Classification Report
- **Persistence:** Model and label encoder saved via Joblib

---

## Project Structure

```
hdi-predictor/
│
├── data/
│   ├── HDR25_raw.csv          # Official UNDP dataset (raw, wide format)
│   ├── hdi_cleaned.csv        # Cleaned, reshaped, labeled dataset
│   └── prepare_real_data.py   # Reshapes raw UNDP data into model-ready format
│
├── model/
│   ├── train_model.py         # Trains the Decision Tree, saves model + metrics
│   ├── generate_charts.py     # Generates dashboard chart images
│   ├── hdi_model.joblib       # Trained model
│   ├── label_encoder.joblib   # Encodes/decodes HDI Category labels
│   └── metrics.json           # Accuracy, sample count, feature importances
│
├── static/
│   ├── css/style.css
│   ├── js/script.js
│   └── charts/                # Generated PNG charts for the dashboard
│
├── templates/
│   ├── index.html             # Home page
│   ├── predict.html           # Prediction + comparison tool
│   └── dashboard.html         # Chart dashboard
│
├── app.py                     # Flask application
├── requirements.txt
├── Procfile                   # Render/Gunicorn start command
└── README.md
```

---

## Running Locally

```powershell
# Clone the repo
git clone https://github.com/YOUR_USERNAME/hdi-predictor.git
cd hdi-predictor

# Create and activate a virtual environment
python -m venv venv
venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Prepare the dataset (only needed if hdi_cleaned.csv doesn't exist yet)
python data\prepare_real_data.py

# Train the model
python model\train_model.py

# Generate dashboard charts
python model\generate_charts.py

# Run the app
python app.py
```

Visit `http://127.0.0.1:5000` in your browser.

---

## Dataset

This project uses UNDP's official **Composite Indices Complete Time Series** dataset, covering ~195 countries from 1990–2023. The raw wide-format file is reshaped into a long format with one row per country per year, then labeled into HDI categories using UNDP's official thresholds:

| HDI Score | Category |
|---|---|
| ≥ 0.80 | Very High |
| 0.70 – 0.79 | High |
| 0.55 – 0.69 | Medium |
| < 0.55 | Low |

Source: [UNDP Human Development Reports — Data Center](https://hdr.undp.org/data-center)

---

## Deployment

Deployed on [Render](https://render.com) as a Gunicorn-served Flask web service.

- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn app:app`

---

## Disclaimer

This tool provides estimates for educational/demonstration purposes only. It is not an official UNDP tool and should not be used for research, policy, or academic reporting. Reference country values used in the "load sample country" feature are approximate and illustrative, not official figures.
