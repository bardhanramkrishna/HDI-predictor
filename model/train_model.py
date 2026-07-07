import os
import json
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

# -------------------------------
# File Paths
# -------------------------------
DATA_PATH = "data/hdi_cleaned.csv"
MODEL_PATH = "model/hdi_model.joblib"
ENCODER_PATH = "model/label_encoder.joblib"
METRICS_PATH = "model/metrics.json"

# -------------------------------
# Dataset Columns
# -------------------------------
FEATURES = [
    "Life Expectancy",
    "Mean Years of Schooling",
    "Expected Years of Schooling",
    "GNI per Capita"
]

TARGET = "HDI Category"


def train():

    # -------------------------------
    # Load Dataset
    # -------------------------------
    print("Loading dataset...")

    df = pd.read_csv(DATA_PATH)

    print(f"Dataset Shape: {df.shape}")
    print(df.head())

    # -------------------------------
    # Split Features & Target
    # -------------------------------
    X = df[FEATURES]
    y = df[TARGET]

    # -------------------------------
    # Encode Target Labels
    # Example:
    # High -> 0
    # Low -> 1
    # Medium -> 2
    # Very High -> 3
    # -------------------------------
    encoder = LabelEncoder()
    y_encoded = encoder.fit_transform(y)

    # -------------------------------
    # Train Test Split
    # -------------------------------
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y_encoded,
        test_size=0.20,
        random_state=42,
        stratify=y_encoded
    )

    # -------------------------------
    # Train Decision Tree
    # -------------------------------
    print("\nTraining model...")

    model = DecisionTreeClassifier(random_state=42)

    model.fit(X_train, y_train)

    # -------------------------------
    # Predictions
    # -------------------------------
    y_pred = model.predict(X_test)

    # -------------------------------
    # Evaluation
    # -------------------------------
    accuracy = accuracy_score(y_test, y_pred)

    cm = confusion_matrix(y_test, y_pred)

    report = classification_report(
        y_test,
        y_pred,
        target_names=encoder.classes_
    )

    print("\n" + "=" * 50)
    print(f"Accuracy : {accuracy * 100:.2f}%")
    print("=" * 50)

    print("\nConfusion Matrix\n")
    print(cm)

    print("\nClassification Report\n")
    print(report)

    # -------------------------------
    # Create Model Folder
    # -------------------------------
    os.makedirs("model", exist_ok=True)

    # -------------------------------
    # Save Model
    # -------------------------------
    joblib.dump(model, MODEL_PATH)

    # -------------------------------
    # Save Encoder
    # -------------------------------
    joblib.dump(encoder, ENCODER_PATH)

    print("\nModel Saved Successfully")

    # -------------------------------
    # Feature Importance
    # -------------------------------
    importance = {}

    for feature, value in zip(FEATURES, model.feature_importances_):
        importance[feature] = round(float(value), 3)

    # -------------------------------
    # Save Metrics
    # -------------------------------
    metrics = {
        "accuracy": round(accuracy * 100, 2),
        "total_samples": int(len(df)),
        "training_samples": int(len(X_train)),
        "testing_samples": int(len(X_test)),
        "categories": encoder.classes_.tolist(),
        "feature_importance": importance
    }

    with open(METRICS_PATH, "w") as file:
        json.dump(metrics, file, indent=4)

    print("Metrics Saved Successfully")

    # -------------------------------
    # Print Feature Importance
    # -------------------------------
    print("\nFeature Importance")

    for key, value in importance.items():
        print(f"{key:<30} : {value}")

    print("\nTraining Completed Successfully.")


if __name__ == "__main__":
    train()