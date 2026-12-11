"""Prepare the public heart-failure data locally; this module never calls Azure."""

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, balanced_accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split


TARGET = "DEATH_EVENT"
FEATURES = [
    "age", "anaemia", "creatinine_phosphokinase", "diabetes",
    "ejection_fraction", "high_blood_pressure", "platelets",
    "serum_creatinine", "serum_sodium", "sex", "smoking",
]
MLTABLE = """$schema: https://azuremlschemas.azureedge.net/latest/MLTable.schema.json
paths:
  - file: ./heart.csv
transformations:
  - read_delimited:
      delimiter: ','
      encoding: utf8
      header: all_files_same_headers
      infer_column_types: true
"""


def prepare_data(csv_path, output_dir):
    """Validate measurements, exclude follow-up time, and reserve a test set."""
    data = pd.read_csv(csv_path)
    required = set(FEATURES + [TARGET, "time"])
    if set(data.columns) != required:
        raise ValueError("Use the original 13-column UCI heart-failure CSV.")
    data = data[FEATURES + [TARGET]].apply(pd.to_numeric, errors="raise")
    if not np.isfinite(data.to_numpy()).all():
        raise ValueError("Measurements and labels must be finite and non-missing.")
    if set(data[TARGET].unique()) != {0, 1}:
        raise ValueError("DEATH_EVENT must contain both classes, coded as 0 and 1.")
    binary_features = ["anaemia", "diabetes", "high_blood_pressure", "sex", "smoking"]
    if not data[binary_features].isin([0, 1]).all().all():
        raise ValueError("Binary input features must be coded as 0 and 1.")
    data[FEATURES] = data[FEATURES].astype("float64")
    data[TARGET] = data[TARGET].astype("int64")
    train, test = train_test_split(
        data, test_size=0.2, random_state=42, stratify=data[TARGET]
    )
    if train[TARGET].value_counts().min() < 5:
        raise ValueError("Each training class needs at least five rows for five folds.")
    output_dir = Path(output_dir)
    for name, frame in [("train", train), ("test", test)]:
        folder = output_dir / name
        folder.mkdir(parents=True, exist_ok=True)
        frame.to_csv(folder / "heart.csv", index=False)
        (folder / "MLTable").write_text(MLTABLE, encoding="utf-8")
    (output_dir / "sample-request.json").write_text(
        json.dumps(make_request(test)), encoding="utf-8"
    )
    return train, test


def make_request(frame):
    """Build the split-oriented input expected by Azure ML's MLflow serving."""
    features = frame.loc[:, FEATURES].astype("float64")
    if not np.isfinite(features.to_numpy()).all():
        raise ValueError("Scoring features must be finite and non-missing.")
    return {"input_data": json.loads(features.to_json(orient="split", index=True))}


def evaluate_predictions(labels, predictions):
    """Compare predicted classes with held-out labels, not with training labels."""
    labels = list(labels)
    predictions = list(predictions)
    if len(labels) != len(predictions) or not labels:
        raise ValueError("Provide one prediction per held-out label.")
    if not pd.Series(labels).isin([0, 1]).all():
        raise ValueError("Expected held-out labels coded as 0 and 1.")
    if not pd.Series(predictions).isin([0, 1]).all():
        raise ValueError("Expected class predictions coded as 0 and 1.")
    return {
        "accuracy": float(accuracy_score(labels, predictions)),
        "balanced_accuracy": float(balanced_accuracy_score(labels, predictions)),
        "confusion_matrix": confusion_matrix(labels, predictions, labels=[0, 1]).tolist(),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    training, testing = prepare_data(args.csv, args.output)
    print(f"Prepared {len(training)} training rows and {len(testing)} held-out rows.")
