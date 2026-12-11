"""Offline preparation and SDK v2 definitions; no authentication on import."""

import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import random


SOURCE_URL = (
    "https://archive.ics.uci.edu/static/public/519/"
    "heart+failure+clinical+records.zip"
)
SOURCE_SHA256 = "9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912"
TARGET = "DEATH_EVENT"
FEATURES = [
    "age", "anaemia", "creatinine_phosphokinase", "diabetes",
    "ejection_fraction", "high_blood_pressure", "platelets",
    "serum_creatinine", "serum_sodium", "sex", "smoking",
]
COLUMNS = FEATURES + ["time", TARGET]
BINARY = {"anaemia", "diabetes", "high_blood_pressure", "sex", "smoking", TARGET}
DATA_VERSION = "1"
DATA_NAME = "heart-failure-baseline-train"
TAGS = {"course": "data-science-for-beginners", "lesson": "19"}


def read_source(path):
    """Validate the exact public source before making a training copy."""
    content = Path(path).read_bytes()
    if hashlib.sha256(content).hexdigest() != SOURCE_SHA256:
        raise ValueError("Source checksum differs. Verify provenance; do not silently replace version 1.")
    reader = csv.DictReader(io.StringIO(content.decode("utf-8-sig")))
    if reader.fieldnames != COLUMNS:
        raise ValueError("Expected the original 13 columns in source order.")
    rows = []
    for source_row in reader:
        row = {name: float(source_row[name]) for name in COLUMNS}
        if not all(math.isfinite(value) for value in row.values()):
            raise ValueError("Source contains missing or non-finite numeric values.")
        if any(row[name] not in (0, 1) for name in BINARY):
            raise ValueError("Binary columns must be numeric 0/1.")
        rows.append(row)
    if len(rows) != 299 or sum(row[TARGET] for row in rows) != 96:
        raise ValueError("Expected 299 records, with 96 deaths and 203 non-deaths.")
    return rows


def split_rows(rows):
    """Fixed stratified holdout; never pass the test rows to model selection."""
    train, test = [], []
    rng = random.Random(42)
    for label in (0, 1):
        group = [dict(row) for row in rows if row[TARGET] == label]
        rng.shuffle(group)
        count = round(len(group) * 0.2)
        test.extend(group[:count])
        train.extend(group[count:])
    rng.shuffle(train)
    rng.shuffle(test)
    return train, test


def make_payload(rows):
    """MLflow no-code endpoint format, not a clinical input validator."""
    if not rows:
        raise ValueError("At least one input row is required.")
    data = []
    for row in rows:
        if set(row) != set(FEATURES):
            raise ValueError("Supply exactly the 11 baseline features; exclude time and DEATH_EVENT.")
        values = [row[name] for name in FEATURES]
        if any(isinstance(v, bool) or not isinstance(v, (int, float))
               or not math.isfinite(v) for v in values):
            raise ValueError("Features must be finite JSON numbers, not strings or booleans.")
        if any(row[name] not in (0, 1) for name in BINARY - {TARGET}):
            raise ValueError("Binary features must be 0/1.")
        data.append(values)
    return {"input_data": {"columns": FEATURES.copy(), "index": list(range(len(data))), "data": data}}


def validate_predictions(response, expected_count):
    values = json.loads(response) if isinstance(response, str) else response
    if not isinstance(values, list) or len(values) != expected_count:
        raise ValueError("Expected one prediction per input row.")
    if any(type(value) not in (int, float) or value not in (0, 1) for value in values):
        raise ValueError("Expected numeric 0/1 class labels, not guaranteed particular labels.")
    return values


def prepare_data(source, output):
    """Write derived MLTable/CSV files locally; never download or upload."""
    rows = read_source(source)
    train, test = split_rows(rows)
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    for name, subset in (("train", train), ("test", test)):
        folder = output / name
        folder.mkdir(exist_ok=True)
        with (folder / "records.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=FEATURES + [TARGET], extrasaction="ignore")
            writer.writeheader()
            writer.writerows(subset)
        (folder / "MLTable").write_text(
            "paths:\n  - file: ./records.csv\ntransformations:\n"
            "  - read_delimited:\n      delimiter: ','\n"
            "      encoding: utf8\n      header: all_files_same_headers\n"
            "  - convert_column_types:\n"
            f"      - columns: [{TARGET}]\n        column_type: int\n",
            encoding="utf-8",
        )
    payload = make_payload([{key: row[key] for key in FEATURES} for row in test])
    (output / "request.json").write_text(json.dumps(payload, allow_nan=False, indent=2), encoding="utf-8")
    manifest = {
        "source_url": SOURCE_URL, "source_sha256": SOURCE_SHA256,
        "data_name": DATA_NAME, "data_version": DATA_VERSION,
        "split_seed": 42, "train_rows": len(train), "test_rows": len(test),
        "features": FEATURES, "target": TARGET, "excluded": ["time"],
        "derived_sha256": {
            name: hashlib.sha256((output / name / "records.csv").read_bytes()).hexdigest()
            for name in ("train", "test")
        },
    }
    (output / "data-manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest


def build_training_job(compute_name, data_id, job_name):
    from azure.ai.ml import Input, automl
    from azure.ai.ml.constants import AssetTypes

    job = automl.classification(
        name=job_name, experiment_name="heart-failure-education",
        compute=compute_name,
        training_data=Input(type=AssetTypes.MLTABLE, path=data_id),
        target_column_name=TARGET, primary_metric="AUC_weighted",
        n_cross_validations=3, enable_model_explainability=False, tags=TAGS,
    )
    job.set_limits(
        timeout_minutes=20, trial_timeout_minutes=5,
        max_trials=3, max_concurrent_trials=1,
        enable_early_termination=True,
    )
    job.set_training(
        enable_vote_ensemble=False, enable_stack_ensemble=False,
        allowed_training_algorithms=["LogisticRegression", "RandomForest"],
    )
    return job


def build_compute(name, size):
    from azure.ai.ml.entities import AmlCompute

    return AmlCompute(
        name=name, size=size, min_instances=0, max_instances=1,
        idle_time_before_scale_down=120, tags=TAGS,
    )


def build_endpoint(name, model_id, size, *, environment_id):
    from azure.ai.ml.entities import CodeConfiguration, ManagedOnlineDeployment, ManagedOnlineEndpoint

    endpoint = ManagedOnlineEndpoint(name=name, auth_mode="aad_token", tags=TAGS)
    deployment = ManagedOnlineDeployment(
        name="blue", endpoint_name=name, model=model_id,
        instance_type=size, instance_count=1, environment=environment_id, tags=TAGS,
        code_configuration=CodeConfiguration(
            code=str(Path(__file__).parent / "scoring"), scoring_script="score.py"
        ),
    )
    return endpoint, deployment


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Prepare local heart-failure data without Azure.")
    parser.add_argument("source", type=Path)
    parser.add_argument("--output", type=Path, default=Path("artifacts"))
    args = parser.parse_args()
    print(json.dumps(prepare_data(args.source, args.output), indent=2))
