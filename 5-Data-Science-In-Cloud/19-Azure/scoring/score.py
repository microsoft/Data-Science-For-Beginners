"""Score the verified course model using its existing curated runtime."""

import json
import math
import os
from pathlib import Path


def init():
    import mlflow.pyfunc

    global model, columns
    descriptors = list(Path(os.environ["AZUREML_MODEL_DIR"]).rglob("MLmodel"))
    if len(descriptors) != 1:
        raise ValueError("Expected one registered MLflow model.")
    model = mlflow.pyfunc.load_model(str(descriptors[0].parent))
    columns = model.metadata.get_input_schema().input_names()


def request_rows(raw_data, expected_columns):
    payload = json.loads(raw_data)
    if not isinstance(payload, dict) or set(payload) != {"input_data"}:
        raise ValueError("Expected the input_data envelope.")
    table = payload["input_data"]
    if not isinstance(table, dict) or set(table) != {"columns", "index", "data"}:
        raise ValueError("Expected columns, index and data.")
    if table["columns"] != expected_columns:
        raise ValueError("Columns must match the model signature in order.")
    rows = table["data"]
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected at least one row.")
    if table["index"] != list(range(len(rows))):
        raise ValueError("Expected a zero-based consecutive row index.")
    for row in rows:
        if not isinstance(row, list) or len(row) != len(expected_columns):
            raise ValueError("Row width must match the model signature.")
        if any(type(value) not in (int, float) or not math.isfinite(value) for value in row):
            raise ValueError("Features must be finite numbers, not booleans or strings.")
    return rows


def run(raw_data):
    import pandas as pd

    try:
        rows = request_rows(raw_data, columns)
    except (ValueError, TypeError, OverflowError):
        from azureml_inference_server_http.api.aml_response import AMLResponse

        return AMLResponse({
            "error": {
                "code": "InvalidRequest",
                "message": "Request does not match the model input schema.",
            }
        }, 400, json_str=True)
    frame = pd.DataFrame(rows, columns=columns, dtype=float)
    return model.predict(frame).tolist()
