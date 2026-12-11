"""Offline input and isolation checks; these are not Cosmos execution evidence."""

from contextlib import redirect_stdout
from io import StringIO
import json
import os
from types import ModuleType, SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from validate_cosmos import SYSTEM_FIELDS, exercise, expect_http_status, load_documents, main, validate_endpoint


class CosmosInputs(unittest.TestCase):
    def test_imports_are_separate_id_bearing_documents(self):
        people, tweets = load_documents()
        self.assertEqual(len(people), 6)
        self.assertEqual(len(tweets), 10)
        self.assertEqual({item["id"] for item in people}, {f"person-{n}" for n in range(1, 7)})
        self.assertTrue(all(not SYSTEM_FIELDS.intersection(item) for item in tweets))
        self.assertEqual(sum("Microsoft" in item["text"] for item in tweets), 6)

    def test_cloud_and_non_https_endpoints_require_explicit_scope(self):
        self.assertEqual(validate_endpoint("https://localhost:8081/"), "local-emulator")
        for endpoint in (
            "http://localhost:8081/", "https://example.com/",
            "https://shared.documents.azure.com/",
            "https://dsbeg-validate-test.documents.azure.com/?key=secret",
            "https://dsbeg-validate-test.documents.azure.com.evil.example/",
        ):
            with self.subTest(endpoint=endpoint), self.assertRaises(ValueError):
                validate_endpoint(endpoint, allow_cloud=True)
        endpoint = "https://dsbeg-validate-test.documents.azure.com/"
        with self.assertRaises(ValueError):
            validate_endpoint(endpoint)
        self.assertEqual(validate_endpoint(endpoint, allow_cloud=True), "azure-nosql-service")

    def test_failed_query_still_removes_only_the_created_database(self):
        client = Mock()
        container = client.create_database.return_value.create_container.return_value
        container.read.return_value = {"partitionKey": {"paths": ["/id"]}}
        container.read_item.side_effect = lambda *, item, partition_key: next(
            document for items in load_documents() for document in items
            if document["id"] == item
        )
        container.query_items.return_value = []
        client.query_databases.return_value = []
        with self.assertRaisesRegex(AssertionError, "six people"):
            exercise(client, Mock())
        created_id = client.create_database.call_args.kwargs["id"]
        self.assertTrue(created_id.startswith("dsbeg-validation-"))
        client.delete_database.assert_called_once_with(created_id)

    def test_failed_creation_never_deletes_an_existing_database(self):
        client = Mock()
        client.create_database.side_effect = RuntimeError("database was not created")
        with self.assertRaises(RuntimeError):
            exercise(client, Mock())
        client.delete_database.assert_not_called()

    def test_prepared_database_never_uses_data_plane_resource_creation_or_deletion(self):
        client = Mock()
        database = client.get_database_client.return_value
        database.get_container_client.return_value.read.return_value = {
            "partitionKey": {"paths": ["/wrong"]}
        }
        with self.assertRaisesRegex(AssertionError, "partition key"):
            exercise(client, Mock(), "dsbeg-validation-unit")
        client.create_database.assert_not_called()
        database.create_container.assert_not_called()
        client.delete_database.assert_not_called()
        with self.assertRaises(ValueError):
            exercise(client, Mock(), "shared-database")

    def test_wrong_service_error_cannot_pass_negative_checks(self):
        class ServiceError(Exception):
            def __init__(self, status):
                self.status_code = status

        rejected = Mock(side_effect=ServiceError(400))
        self.assertEqual(expect_http_status(rejected, 400, ServiceError), 400)
        with self.assertRaises(AssertionError):
            expect_http_status(Mock(side_effect=ServiceError(403)), 400, ServiceError)
        with self.assertRaises(AssertionError):
            expect_http_status(Mock(), 400, ServiceError)

    def test_service_failures_are_sanitized_but_programmer_errors_propagate(self):
        class AzureFailure(Exception):
            status_code = 403

        client = Mock()
        modules = {
            "azure": ModuleType("azure"),
            "azure.core": ModuleType("azure.core"),
            "azure.core.exceptions": SimpleNamespace(AzureError=AzureFailure),
            "azure.cosmos": SimpleNamespace(CosmosClient=client, PartitionKey=Mock()),
            "azure.cosmos.exceptions": SimpleNamespace(CosmosHttpResponseError=AzureFailure),
        }
        with (
            patch.dict("sys.modules", modules),
            patch("validate_cosmos.importlib.metadata.version", return_value="test"),
            patch.dict(os.environ, {"COSMOS_KEY": "test-key", "COSMOS_ENDPOINT": "https://localhost:8081/"}),
        ):
            client.side_effect = AzureFailure("private provider response")
            output = StringIO()
            with redirect_stdout(output):
                self.assertEqual(main(["--run"]), 1)
            report = json.loads(output.getvalue())
            self.assertEqual(report["http_status"], 403)
            self.assertEqual(report["failed_stage"], "authenticated service connection")
            self.assertNotIn("private provider response", output.getvalue())
            client.side_effect = TypeError("programmer error")
            with self.assertRaisesRegex(TypeError, "programmer error"):
                main(["--run"])


if __name__ == "__main__":
    unittest.main()
