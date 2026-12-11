"""Run with python -m unittest discover -s . -p test_cloud_workflow.py -v."""

import json
from pathlib import Path
import shutil
import socket
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch
import uuid

from cloud_workflow import (
    FEATURES, build_compute, build_endpoint, build_training_job,
    make_payload, prepare_data, read_source, split_rows, validate_predictions,
)
from reference_workflow import connect, deploy_and_score, register_selected, require_owned, require_scope, train


class OfflineContractTests(unittest.TestCase):
    def setUp(self):
        self.row = dict(zip(FEATURES, [60, 0, 582, 0, 35, 1, 265000, 1.2, 137, 1, 0]))

    def test_payload_round_trip_and_feature_order(self):
        payload = make_payload([self.row, self.row])
        self.assertEqual(json.loads(json.dumps(payload, allow_nan=False)), payload)
        self.assertEqual(payload["input_data"]["columns"], FEATURES)
        self.assertEqual(payload["input_data"]["index"], [0, 1])
        self.assertEqual(len(payload["input_data"]["data"][0]), 11)

    def test_rejects_leakage_missing_nonfinite_and_non_numeric_features(self):
        for change in ({"time": 20}, {"DEATH_EVENT": 1}, {"age": float("nan")},
                       {"age": "60"}, {"anaemia": 2}, {"anaemia": True}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                make_payload([{**self.row, **change}])
        with self.assertRaises(ValueError):
            make_payload([{k: v for k, v in self.row.items() if k != "age"}])
        with self.assertRaises(ValueError):
            make_payload([])

    def test_response_checks_shape_not_a_guaranteed_prediction(self):
        self.assertEqual(validate_predictions("[1, 0]", 2), [1, 0])
        for response in ("[0]", "[0, 2]", '{"error": "failed"}', '["0", "1"]'):
            with self.subTest(response=response), self.assertRaises(ValueError):
                validate_predictions(response, 2)

    def test_fixed_stratified_split_is_disjoint(self):
        rows = [{"id": i, "DEATH_EVENT": int(i < 96)} for i in range(299)]
        train, test = split_rows(rows)
        self.assertEqual((len(train), len(test)), (239, 60))
        self.assertEqual(sum(r["DEATH_EVENT"] for r in test), 19)
        self.assertFalse({r["id"] for r in train} & {r["id"] for r in test})
        self.assertEqual((train, test), split_rows(rows))

    def test_source_change_fails_before_csv_use(self):
        with patch.object(Path, "read_bytes", return_value=b"changed"):
            with self.assertRaisesRegex(ValueError, "checksum"):
                read_source("unused.csv")

    def test_prepared_files_keep_holdout_and_leakage_separate(self):
        output = Path(__file__).parent / "artifacts" / f"test-{uuid.uuid4().hex}"
        rows = [{**self.row, "time": i, "DEATH_EVENT": int(i < 96)} for i in range(299)]
        try:
            with patch("cloud_workflow.read_source", return_value=rows):
                manifest = prepare_data("unused.csv", output)
            self.assertEqual((manifest["train_rows"], manifest["test_rows"]), (239, 60))
            import csv
            with (output / "train" / "records.csv").open(encoding="utf-8") as handle:
                prepared = list(csv.DictReader(handle))
            self.assertNotIn("time", prepared[0])
            self.assertIn("DEATH_EVENT", prepared[0])
            request = json.loads((output / "request.json").read_text(encoding="utf-8"))
            self.assertNotIn("DEATH_EVENT", request["input_data"]["columns"])
            self.assertEqual(len(request["input_data"]["data"]), 60)
            self.assertTrue((output / "train" / "MLTable").is_file())
        finally:
            if output.exists():
                shutil.rmtree(output)

    def test_cloud_stages_require_explicit_opt_in(self):
        client = Mock()
        for action in (lambda: connect(), lambda: train(client, ".", "unused"),
                       lambda: deploy_and_score(client, ".", "unused")):
            with self.assertRaises(PermissionError):
                action()
        self.assertEqual(client.mock_calls, [])

    def test_cleanup_scope_and_ownership_fail_closed(self):
        client = Mock(subscription_id="s", resource_group_name="g", workspace_name="w")
        with self.assertRaises(ValueError):
            require_scope(client, {"scope": ["s", "g", "another-workspace"]})
        with self.assertRaises(ValueError):
            require_owned(Mock(tags={"course_run": "someone-else"}), {"run": "mine"})

    def test_training_refuses_changed_data_and_existing_receipt_before_mutation(self):
        output = Path(__file__).parent / "artifacts" / f"test-{uuid.uuid4().hex}"
        rows = [{**self.row, "time": i, "DEATH_EVENT": int(i < 96)} for i in range(299)]
        client = Mock()
        try:
            with patch("cloud_workflow.read_source", return_value=rows):
                prepare_data("unused.csv", output)
            csv_path = output / "train" / "records.csv"
            original = csv_path.read_bytes()
            csv_path.write_bytes(original + b"\n")
            with self.assertRaisesRegex(ValueError, "changed after preparation"):
                train(client, output, "Standard_DS3_v2", approved=True)
            csv_path.write_bytes(original)
            (output / "lineage.json").write_text("{}", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "receipt already exists"):
                train(client, output, "Standard_DS3_v2", approved=True)
            self.assertEqual(client.mock_calls, [])
        finally:
            if output.exists():
                shutil.rmtree(output)

    def test_registration_lists_automl_children_and_requires_environment_evidence(self):
        output = Path(__file__).parent / "artifacts" / f"test-{uuid.uuid4().hex}"
        client = Mock(subscription_id="s", resource_group_name="g", workspace_name="w")
        parent = Mock(name="parent", status="Completed", tags={"course_run": "mine"})
        child = SimpleNamespace(
            name="selected-child", status="Completed", properties={"score": "0.75"}, tags={}
        )
        client.jobs.get.return_value = parent
        client.jobs.list.return_value = [child]
        client.models.create_or_update.return_value = SimpleNamespace(id="azureml:heart-failure-mine:1", version="1")
        try:
            output.mkdir(parents=True)
            (output / "lineage.json").write_text(json.dumps({
                "scope": ["s", "g", "w"], "job": "parent", "run": "mine",
                "data_id": "azureml:training-data:1",
            }), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "resolved versioned"):
                register_selected(client, output, child.name, 0.75, approved=True)
            with self.assertRaisesRegex(ValueError, "does not match"):
                register_selected(client, output, child.name, 0.8, approved=True)
            with self.assertRaisesRegex(ValueError, "not listed"):
                register_selected(client, output, "unrelated-child", 0.75, approved=True)
            client.models.create_or_update.assert_not_called()
            receipt = register_selected(
                client, output, child.name, 0.75,
                reviewed_environment_id="azureml:reviewed-training-environment:41", approved=True,
            )
            self.assertEqual(receipt["training_environment_id"], "azureml:reviewed-training-environment:41")
            self.assertTrue(all(call.args == ("parent",) for call in client.jobs.get.call_args_list))
            self.assertEqual(client.models.create_or_update.call_args.args[0].path,
                             "azureml://jobs/selected-child/outputs/artifacts/paths/outputs/mlflow-model")
        finally:
            if output.exists():
                shutil.rmtree(output)

    def test_sdk_entities_construct_without_network(self):
        with patch.object(socket.socket, "connect", side_effect=AssertionError("Network forbidden")):
            compute = build_compute("ds19-offline", "Standard_DS3_v2")
            job = build_training_job("ds19-offline", "azureml:heart-failure-baseline-train:1", "ds19-test")
            endpoint, deployment = build_endpoint("ds19-offline", "azureml:heart-failure:1", "Standard_DS3_v2")
            self.assertEqual((compute.min_instances, compute.max_instances), (0, 1))
            self.assertEqual(job.limits.timeout_minutes, 20)
            self.assertEqual(job.limits.max_concurrent_trials, 1)
            self.assertEqual(job.n_cross_validations, 3)
            self.assertFalse(job.training.enable_vote_ensemble)
            self.assertEqual(endpoint.auth_mode, "aad_token")
            self.assertEqual(deployment.instance_count, 1)
            from azure.ai.ml import MLClient
            from azure.ai.ml.entities import Data, Environment, Model
            from azure.ai.ml.constants import AssetTypes
            from azure.identity import AzureCliCredential
            credential = AzureCliCredential()
            client = MLClient(
                credential, "00000000-0000-0000-0000-000000000000", "offline-rg", "offline-ws",
                enable_telemetry=False,
            )
            require_scope(client, {"scope": [client.subscription_id, "offline-rg", "offline-ws"]})
            # Serialization exercises the SDK schema, not just Python argument acceptance.
            import io
            for entity in (compute, job, deployment):
                stream = io.StringIO()
                entity.dump(stream)
                self.assertTrue(stream.getvalue())
            endpoint_document = endpoint.dump()
            self.assertEqual(endpoint_document["auth_mode"], "aad_token")
            self.assertEqual(endpoint_document["name"], "ds19-offline")
            data = Data(name="offline-data", version="1", type=AssetTypes.MLTABLE,
                        path="azureml://datastores/workspaceblobstore/paths/offline/train")
            model = Model(name="offline-model", version="1", type=AssetTypes.MLFLOW_MODEL,
                          path="azureml://jobs/offline-child/outputs/artifacts/paths/outputs/mlflow-model")
            environment = Environment(name="offline-environment", version="1",
                                      image="example.invalid/offline-image:1")
            for entity in (data, model, environment):
                stream = io.StringIO()
                entity.dump(stream)
                self.assertIn("version: '1'", stream.getvalue())


if __name__ == "__main__":
    unittest.main()
