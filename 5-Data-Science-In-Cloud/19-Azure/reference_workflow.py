"""Explicit opt-in Azure operations used by the reference notebook."""

import json
import hashlib
import math
import os
from pathlib import Path
import re
import time
import uuid

from cloud_workflow import (
    DATA_NAME, DATA_VERSION, FEATURES, TAGS, build_compute, build_endpoint,
    build_training_job, validate_predictions,
)


def connect(*, approved=False):
    if not approved:
        raise PermissionError("Approve workspace, permissions, quota and budget before connecting.")
    from azure.ai.ml import MLClient
    from azure.identity import AzureCliCredential

    subscription = os.environ["AZURE_SUBSCRIPTION_ID"]
    return MLClient(
        AzureCliCredential(subscription=subscription),
        subscription,
        os.environ["AZURE_RESOURCE_GROUP"],
        os.environ["AZUREML_WORKSPACE_NAME"],
    )


def save_receipt(folder, receipt):
    path = Path(folder) / "lineage.json"
    path.write_text(json.dumps(receipt, indent=2), encoding="utf-8")


def require_scope(client, receipt):
    actual = [client.subscription_id, client.resource_group_name, client.workspace_name]
    if receipt["scope"] != actual:
        raise ValueError("Receipt belongs to a different subscription/resource group/workspace.")


def require_owned(resource, receipt):
    if (resource.tags or {}).get("course_run") != receipt["run"]:
        raise ValueError("Refusing to modify a resource not tagged for this exact course run.")


def wait_for_operation(poller, *, timeout=600):
    """Bound local waiting; a timeout still requires checking and cleanup."""
    poller.wait(timeout=timeout)
    if not poller.done():
        raise TimeoutError("Azure operation is still pending; inspect its state and run scoped cleanup.")
    return poller.result()


def resolve_environment(client, reference):
    """Read an immutable environment version, never silently resolve latest."""
    from azure.ai.ml import MLClient
    from azure.identity import AzureCliCredential

    registry = re.fullmatch(
        r"azureml://registries/([^/]+)/environments/([^/]+)/versions/([^/]+)", reference
    )
    short = re.fullmatch(r"azureml:([^:]+):([^:]+)", reference)
    prefix = (
        f"/subscriptions/{client.subscription_id}/resourceGroups/{client.resource_group_name}"
        f"/providers/Microsoft.MachineLearningServices/workspaces/{client.workspace_name}"
    )
    workspace = re.fullmatch(
        re.escape(prefix) + r"/environments/([^/]+)/versions/([^/]+)", reference,
        flags=re.IGNORECASE,
    )
    if registry:
        registry_name, name, version = registry.groups()
        operations = MLClient(
            AzureCliCredential(subscription=client.subscription_id), registry_name=registry_name
        ).environments
    elif short or workspace:
        name, version = (short or workspace).groups()
        operations = client.environments
    else:
        raise ValueError("Use a versioned registry or current-workspace environment reference.")
    if version.lower() == "latest":
        raise ValueError("An environment label is not a resolved version.")
    environment = operations.get(name=name, version=version)
    if str(environment.version) != version or not environment.id:
        raise ValueError("Environment resolution did not return the requested immutable version.")
    return environment


def inspect_model_artifacts(folder):
    """Inspect metadata without loading or unpickling a trained model."""
    import yaml

    folder = Path(folder).resolve()
    descriptors = list(folder.rglob("MLmodel"))
    if len(descriptors) != 1:
        raise ValueError("Expected exactly one downloaded MLflow MLmodel descriptor.")
    descriptor = descriptors[0]
    metadata = yaml.safe_load(descriptor.read_text(encoding="utf-8"))
    flavor = metadata.get("flavors", {}).get("python_function")
    if not flavor:
        raise ValueError("The selected model needs the MLflow python_function flavor.")
    inputs = metadata.get("signature", {}).get("inputs")
    inputs = json.loads(inputs) if isinstance(inputs, str) else inputs
    if not isinstance(inputs, list) or [item.get("name") for item in inputs] != FEATURES:
        raise ValueError("Model signature must match the 11 baseline features in order.")
    environment = flavor.get("env")
    environment = environment.get("conda") if isinstance(environment, dict) else environment
    if not isinstance(environment, str):
        raise ValueError("The model must declare its exported conda dependency file.")
    dependency_file = (descriptor.parent / environment).resolve()
    if not dependency_file.is_relative_to(descriptor.parent.resolve()) or not dependency_file.is_file():
        raise ValueError("Model dependency file must exist inside the downloaded model.")
    hashes = {}
    for path in sorted(folder.rglob("*")):
        if path.is_file():
            if not path.resolve().is_relative_to(folder):
                raise ValueError("Model artifacts must not link outside their download directory.")
            hashes[str(path.relative_to(folder))] = hashlib.sha256(path.read_bytes()).hexdigest()
    return {"files_sha256": hashes, "features": FEATURES, "dependency_file": environment}


def train(client, folder, size, *, approved=False):
    if not approved:
        raise PermissionError("Training is a paid operation; explicit approval is required.")
    from azure.ai.ml.constants import AssetTypes
    from azure.ai.ml.entities import Data
    from azure.core.exceptions import ResourceNotFoundError

    folder = Path(folder)
    manifest = json.loads((folder / "data-manifest.json").read_text(encoding="utf-8"))
    for split in ("train", "test"):
        actual_hash = hashlib.sha256((folder / split / "records.csv").read_bytes()).hexdigest()
        if actual_hash != manifest["derived_sha256"][split]:
            raise ValueError(f"{split} data changed after preparation; regenerate and review its version.")
    if (folder / "lineage.json").exists():
        raise ValueError("A run receipt already exists. Finish/review its cleanup before starting a new run.")
    run = uuid.uuid4().hex[:12]
    receipt = {
        "run": run,
        "scope": [client.subscription_id, client.resource_group_name, client.workspace_name],
        "compute": f"ds19-{run}", "job": f"ds19-{run}",
        "endpoint": f"ds19-{run}", "manifest": manifest,
        "status": "planned",
    }
    save_receipt(folder, receipt)
    try:
        client.compute.get(receipt["compute"])
    except ResourceNotFoundError:
        pass
    else:
        raise ValueError("Compute name exists; refusing to update it.")
    compute = build_compute(receipt["compute"], size)
    compute.tags = {**TAGS, "course_run": run}
    wait_for_operation(client.compute.begin_create_or_update(compute))
    # Keep one immutable data version for these exact prepared bytes.
    try:
        asset = client.data.get(DATA_NAME, DATA_VERSION)
    except ResourceNotFoundError:
        asset = client.data.create_or_update(Data(
            name=DATA_NAME, version=DATA_VERSION,
            type=AssetTypes.MLTABLE, path=str(folder / "train"),
            tags={**TAGS, "sha256": manifest["derived_sha256"]["train"]},
        ))
    if (asset.tags or {}).get("sha256") != manifest["derived_sha256"]["train"]:
        raise ValueError("Existing data version has a different hash; review a new version.")
    receipt["data_id"] = asset.id
    save_receipt(folder, receipt)
    job = build_training_job(receipt["compute"], asset.id, receipt["job"])
    job.tags = {**TAGS, "course_run": run}
    submitted = client.jobs.create_or_update(job)
    receipt["job"] = submitted.name
    receipt["status"] = "submitted"
    save_receipt(folder, receipt)
    deadline = time.monotonic() + 30 * 60
    previous_status = None
    while time.monotonic() < deadline:
        current = client.jobs.get(submitted.name)
        if current.status != previous_status:
            print(f"{submitted.name}: {getattr(current.status, 'value', current.status)}", flush=True)
            previous_status = current.status
        if current.status in {"Completed", "Failed", "Canceled", "NotResponding"}:
            receipt["status"] = current.status
            save_receipt(folder, receipt)
            if current.status != "Completed":
                raise RuntimeError(f"Training ended with {current.status}; inspect logs and clean up.")
            return receipt
        time.sleep(20)
    wait_for_operation(client.jobs.begin_cancel(submitted.name), timeout=180)
    receipt["status"] = "cancellation-requested-after-30-minutes"
    save_receipt(folder, receipt)
    raise TimeoutError("Monitoring limit reached. Verify cancellation in Studio, then clean up.")


def register_selected(
    client, folder, child_name, reviewed_auc, *, reviewed_environment_id=None, approved=False
):
    if not approved:
        raise PermissionError("Review the selected child job and artifacts before registration.")
    from azure.ai.ml.constants import AssetTypes
    from azure.ai.ml.entities import Model

    folder = Path(folder)
    receipt = json.loads((folder / "lineage.json").read_text(encoding="utf-8"))
    require_scope(client, receipt)
    parent = client.jobs.get(receipt["job"])
    require_owned(parent, receipt)
    # AutoML child runs can be listed even when jobs.get(child_name) is unsupported.
    child = next(
        (item for item in client.jobs.list(parent_job_name=receipt["job"])
         if item.name == child_name),
        None,
    )
    if child is None:
        raise ValueError("Selected job is not listed under this training run.")
    if parent.status != "Completed" or child.status != "Completed":
        raise ValueError("Both parent and selected child must have Completed status.")
    if not math.isfinite(reviewed_auc) or not 0 <= reviewed_auc <= 1:
        raise ValueError("Copy the finite AUC_weighted metric from this child's Metrics tab.")
    reported_score = (child.properties or {}).get("score")
    if reported_score is not None and not math.isclose(
        float(reported_score), reviewed_auc, rel_tol=1e-6, abs_tol=1e-8
    ):
        raise ValueError("Reviewed AUC does not match the selected child's reported score.")
    environment = getattr(child, "environment", None)
    environment_id = environment if isinstance(environment, str) else getattr(environment, "id", None)
    environment_source = "SDK-listed child environment"
    if not environment_id:
        environment_id = reviewed_environment_id
        environment_source = "explicit reviewed versioned environment reference, resolved through SDK"
    if not environment_id or not re.search(r"/versions/[^/]+$|^azureml:[^:]+:[^:]+$", environment_id):
        raise ValueError(
            "The SDK may omit an AutoML child's environment. Copy its resolved versioned "
            "Environment reference from Studio into reviewed_environment_id; do not use a label."
        )
    if environment_id.endswith((":latest", "/latest")):
        raise ValueError("An environment label is not a resolved version.")
    environment_id = resolve_environment(client, environment_id).id
    (folder / "selected-child.json").write_text(json.dumps({
        "name": child.name, "status": child.status,
        "properties": child.properties, "tags": child.tags,
        "training_environment_id": environment_id,
        "environment_source": environment_source,
    }, indent=2), encoding="utf-8")
    model = client.models.create_or_update(Model(
        name=f"heart-failure-{receipt['run']}", version="1",
        type=AssetTypes.MLFLOW_MODEL,
        path=f"azureml://jobs/{child_name}/outputs/artifacts/paths/outputs/mlflow-model",
        tags={**TAGS, "course_run": receipt["run"], "data_id": receipt["data_id"]},
    ))
    receipt.update({
        "child_job": child_name, "training_environment_id": environment_id,
        "environment_source": environment_source,
        "reviewed_AUC_weighted": reviewed_auc,
        "metric_source": "explicit reviewed AUC, checked against SDK child score when available",
        "model_id": model.id, "model_version": model.version,
    })
    save_receipt(folder, receipt)
    # jobs.download also calls jobs.get, which cannot retrieve some AutoML children.
    # Download the registered model instead, using its public asset API.
    model_folder = folder / "registered-model"
    client.models.download(name=model.name, version=model.version, download_path=str(model_folder))
    receipt["model_artifacts"] = inspect_model_artifacts(model_folder)
    save_receipt(folder, receipt)
    return receipt


def deploy_and_score(client, folder, size, *, approved=False):
    if not approved:
        raise PermissionError("Serving requires separate quota, permission and budget approval.")
    from azure.core.exceptions import HttpResponseError, ResourceNotFoundError

    folder = Path(folder)
    receipt = json.loads((folder / "lineage.json").read_text(encoding="utf-8"))
    require_scope(client, receipt)
    if inspect_model_artifacts(folder / "registered-model") != receipt.get("model_artifacts"):
        raise ValueError("Model artifacts changed or were not verified before deployment.")
    environment_id = resolve_environment(client, receipt["training_environment_id"]).id
    try:
        client.online_endpoints.get(receipt["endpoint"])
    except ResourceNotFoundError:
        pass
    else:
        raise ValueError("Endpoint name already exists; inspect it rather than retry creation.")
    endpoint, deployment = build_endpoint(
        receipt["endpoint"], receipt["model_id"], size, environment_id=environment_id
    )
    endpoint.tags = {**TAGS, "course_run": receipt["run"]}
    wait_for_operation(client.online_endpoints.begin_create_or_update(endpoint), timeout=300)
    try:
        wait_for_operation(client.online_deployments.begin_create_or_update(deployment), timeout=1200)
    except Exception:
        try:
            logs = client.online_deployments.get_logs(
                name="blue", endpoint_name=receipt["endpoint"], lines=200
            )
            (folder / "deployment-failure.log").write_text(logs, encoding="utf-8")
        except Exception as log_error:
            receipt["deployment_diagnostics"] = f"Logs unavailable: {type(log_error).__name__}"
            save_receipt(folder, receipt)
        raise
    live_endpoint = client.online_endpoints.get(receipt["endpoint"])
    if not live_endpoint.scoring_uri.startswith("https://") or live_endpoint.auth_mode != "aad_token":
        raise ValueError("Expected an HTTPS managed endpoint with aad_token authentication.")
    live_deployment = client.online_deployments.get("blue", receipt["endpoint"])
    env = live_deployment.environment
    receipt["serving_environment_id"] = env if isinstance(env, str) else getattr(env, "id", None)
    receipt["scoring_uri"] = live_endpoint.scoring_uri
    save_receipt(folder, receipt)
    # Invoke blue explicitly: no production traffic switch is needed.
    response = client.online_endpoints.invoke(
        endpoint_name=receipt["endpoint"], deployment_name="blue",
        request_file=str(folder / "request.json"),
    )
    request = json.loads((folder / "request.json").read_text(encoding="utf-8"))
    predictions = validate_predictions(response, len(request["input_data"]["data"]))
    (folder / "predictions.json").write_text(json.dumps(predictions), encoding="utf-8")
    invalid = {"input_data": {
        "columns": request["input_data"]["columns"][1:],
        "index": [0], "data": [request["input_data"]["data"][0][1:]],
    }}
    invalid_path = folder / "request-invalid.json"
    invalid_path.write_text(json.dumps(invalid), encoding="utf-8")
    try:
        client.online_endpoints.invoke(
            endpoint_name=receipt["endpoint"], deployment_name="blue",
            request_file=str(invalid_path),
        )
    except HttpResponseError as error:
        headers = getattr(error.response, "headers", {}) or {}
        model_status = headers.get("ms-azureml-model-error-statuscode")
        if error.status_code not in (400, 422) and not (
            error.status_code == 424 and str(model_status) in {"400", "422"}
        ):
            raise
        receipt["malformed_input_status"] = error.status_code
        receipt["malformed_input_model_status"] = model_status
        save_receipt(folder, receipt)
    else:
        raise ValueError("Endpoint accepted a missing required column; investigate its signature.")
    return predictions


def cleanup(client, folder, *, confirmed_run=""):
    """Only this receipt's tagged resources; never deletes a workspace or RG."""
    from azure.core.exceptions import ResourceNotFoundError

    folder = Path(folder)
    receipt = json.loads((folder / "lineage.json").read_text(encoding="utf-8"))
    require_scope(client, receipt)
    if not confirmed_run or confirmed_run != receipt["run"]:
        raise PermissionError("Copy the run ID from the receipt after reviewing its resource names.")
    try:
        job = client.jobs.get(receipt["job"])
    except ResourceNotFoundError:
        pass
    else:
        require_owned(job, receipt)
        if job.status not in {"Completed", "Failed", "Canceled"}:
            wait_for_operation(client.jobs.begin_cancel(job.name), timeout=180)
    for kind, operations in (("endpoint", client.online_endpoints), ("compute", client.compute)):
        name = receipt[kind]
        try:
            resource = operations.get(name)
        except ResourceNotFoundError:
            continue
        require_owned(resource, receipt)
        wait_for_operation(operations.begin_delete(name))
        try:
            operations.get(name)
        except ResourceNotFoundError:
            continue
        raise RuntimeError(f"{kind} deletion not yet verified; inspect Studio before leaving.")
    receipt["cleanup"] = "Training compute and endpoint absent; storage/assets/logs remain for review."
    save_receipt(folder, receipt)
    return receipt["cleanup"]
