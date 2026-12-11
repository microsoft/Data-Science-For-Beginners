"""Opt-in Cosmos DB for NoSQL import/query test; never provisions an Azure account."""

import argparse
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import sys
from urllib.parse import urlparse
import uuid


FIXTURES = Path(__file__).resolve().parents[1] / "06-non-relational"
SYSTEM_FIELDS = {"_rid", "_self", "_etag", "_attachments", "_ts"}


def load_documents():
    people = json.loads((FIXTURES / "PersonsData.json").read_text(encoding="utf-8-sig"))
    tweets = json.loads((FIXTURES / "TwitterData.json").read_text(encoding="utf-8-sig"))
    people = [dict(item, id=f"person-{number}") for number, item in enumerate(people, 1)]
    tweets = [{key: value for key, value in item.items() if key not in SYSTEM_FIELDS}
              for item in tweets]
    for items in (people, tweets):
        ids = [item["id"] for item in items]
        if not all(isinstance(value, str) and value for value in ids) or len(set(ids)) != len(ids):
            raise ValueError("Each document must have a unique, nonempty string id")
    return people, tweets


def validate_endpoint(endpoint, allow_cloud=False):
    parsed = urlparse(endpoint)
    if parsed.scheme != "https" or parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise ValueError("Use an HTTPS endpoint without embedded credentials, query or fragment")
    if parsed.path not in ("", "/"):
        raise ValueError("Use the account endpoint, not a document or Explorer URL")
    local = parsed.hostname in ("localhost", "127.0.0.1", "::1")
    if not local and not (
        allow_cloud and parsed.hostname
        and parsed.hostname.startswith("dsbeg-validate-")
        and parsed.hostname.endswith(".documents.azure.com")
    ):
        raise ValueError("Cloud testing requires --allow-cloud and a dedicated dsbeg-validate-* account")
    return "local-emulator" if local else "azure-nosql-service"


def expect_http_status(operation, expected, error_type):
    try:
        operation()
    except error_type as error:
        if error.status_code != expected:
            raise AssertionError(f"Expected HTTP {expected}, got {error.status_code}") from error
        return expected
    raise AssertionError(f"Expected HTTP {expected}, but operation succeeded")


def exercise(client, partition_key, prepared_database=None, http_error_type=None):
    """Use an explicitly prepared database, or create/clean one for the emulator."""
    people, tweets = load_documents()
    if prepared_database and not prepared_database.startswith("dsbeg-validation-"):
        raise ValueError("Prepared database must use the dedicated dsbeg-validation- prefix")
    database_id = prepared_database or f"dsbeg-validation-{uuid.uuid4().hex}"
    database = (client.get_database_client(database_id) if prepared_database
                else client.create_database(id=database_id))
    try:
        if prepared_database:
            persons = database.get_container_client("Persons")
            twitter = database.get_container_client("Tweets")
        else:
            persons = database.create_container(id="Persons", partition_key=partition_key(path="/id"))
            twitter = database.create_container(id="Tweets", partition_key=partition_key(path="/id"))
        for container, documents in ((persons, people), (twitter, tweets)):
            if container.read()["partitionKey"]["paths"] != ["/id"]:
                raise AssertionError("Container partition key must be /id")
            for document in documents:
                container.create_item(document)
                saved = container.read_item(item=document["id"], partition_key=document["id"])
                if any(saved.get(key) != value for key, value in document.items()):
                    raise AssertionError("Imported document did not round-trip")
        all_people = list(persons.query_items(
            query="SELECT * FROM c", enable_cross_partition_query=True
        ))
        younger = list(persons.query_items(
            query="SELECT * FROM c WHERE c.age < 40", enable_cross_partition_query=True
        ))
        matching = list(twitter.query_items(
            query="SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'",
            enable_cross_partition_query=True,
        ))
        all_tweets = list(twitter.query_items(
            query="SELECT * FROM c", enable_cross_partition_query=True
        ))
        if len(all_people) != 6 or len(all_tweets) != 10:
            raise AssertionError("Imports must create six people and ten separate tweets")
        if len(younger) != 4 or {item["firstname"] for item in younger} != {
            "Christophe", "Prema", "Arthur", "Zoe"
        }:
            raise AssertionError("Age query returned the wrong people")
        expected = {item["id"] for item in tweets if "Microsoft" in item["text"]}
        if len(matching) != 6 or {item["id"] for item in matching} != expected:
            raise AssertionError("Case-sensitive LIKE query returned the wrong tweets")
        result = {"people": len(all_people), "under_40": len(younger),
                  "tweets": len(all_tweets), "microsoft_matches": len(matching)}
        if http_error_type:
            result["duplicate_item_http_status"] = expect_http_status(
                lambda: persons.create_item(people[0]), 409, http_error_type
            )
            result["malformed_query_http_status"] = expect_http_status(
                lambda: list(persons.query_items(
                    query="SELECT FROM c", enable_cross_partition_query=True
                )), 400, http_error_type
            )
        return result
    finally:
        if not prepared_database:
            client.delete_database(database_id)
            remaining = client.query_databases(
                query="SELECT * FROM c WHERE c.id = @id",
                parameters=[{"name": "@id", "value": database_id}],
            )
            if list(remaining):
                raise AssertionError("Task-created validation database still exists after cleanup")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true", help="Allow temporary data creation and cleanup")
    parser.add_argument("--allow-cloud", action="store_true", help="Explicit paid-service opt-in")
    parser.add_argument("--entra", action="store_true", help="Use the explicitly selected Azure CLI identity")
    parser.add_argument("--subscription", help="Verified Azure CLI subscription for Entra authentication")
    parser.add_argument("--database", help="Dedicated database/containers prepared through management APIs")
    parser.add_argument("--report", type=Path)
    args = parser.parse_args(argv)
    if not args.run:
        print("BLOCKED: --run is required; no network requests were made.")
        return 2
    try:
        from azure.core.exceptions import AzureError
        from azure.cosmos import CosmosClient, PartitionKey
        from azure.cosmos.exceptions import CosmosHttpResponseError
    except ImportError:
        print("BLOCKED: install tests/requirements-cosmos.txt in an isolated environment.")
        return 2
    endpoint = os.environ.get("COSMOS_ENDPOINT", "https://localhost:8081/")
    key = os.environ.get("COSMOS_KEY")
    if args.entra and not (args.allow_cloud and args.subscription and args.database):
        print("BLOCKED: Entra mode requires --allow-cloud, --subscription and --database.")
        return 2
    if args.database and not args.entra:
        print("BLOCKED: --database is reserved for the explicit Entra cloud path.")
        return 2
    if not args.entra and not key:
        print("BLOCKED: set COSMOS_KEY privately; no credentials are printed or stored.")
        return 2
    report = {"status": "failed", "sdk": importlib.metadata.version("azure-cosmos"),
              "ui_validated": False, "authentication": "entra" if args.entra else "emulator-key"}
    sources = {path: hashlib.sha256(path.read_bytes()).hexdigest()
               for path in (FIXTURES / "PersonsData.json", FIXTURES / "TwitterData.json")}
    credential = None
    stage = "endpoint validation"
    try:
        report["target"] = validate_endpoint(endpoint, args.allow_cloud)
        if report["target"] == "azure-nosql-service" and not args.entra:
            raise ValueError("Cloud validation requires keyless --entra authentication")
        if args.entra and report["target"] != "azure-nosql-service":
            raise ValueError("Entra mode requires a dedicated Azure NoSQL account")
        if args.entra:
            stage = "Entra credential initialization"
            from azure.identity import AzureCliCredential
            credential = AzureCliCredential(subscription=args.subscription)
        options = {"connection_timeout": 15, "read_timeout": 30, "retry_total": 3}
        certificate = os.environ.get("COSMOS_CA_BUNDLE")
        if certificate:
            options["connection_verify"] = certificate
        stage = "authenticated service connection"
        with CosmosClient(endpoint, credential=credential or key, **options) as client:
            stage = "fixture imports, queries and negative cases"
            report["results"] = exercise(
                client, PartitionKey, args.database, CosmosHttpResponseError
            )
        report.update(status="passed", cleanup_owner=(
            "external resource-group owner" if args.database else "validator"
        ))
        if not args.database:
            report["validation_database_removed"] = True
    except (AzureError, AssertionError, ValueError, OSError, ImportError) as error:
        # Service exception text can include account identifiers; keep public
        # reports limited to type/status rather than credentials or raw responses.
        report["error_type"] = type(error).__name__
        report["http_status"] = getattr(error, "status_code", None)
        report["failed_stage"] = stage
    finally:
        if credential:
            credential.close()
        report["sources_unchanged"] = all(
            hashlib.sha256(path.read_bytes()).hexdigest() == old for path, old in sources.items()
        )
        if not report["sources_unchanged"]:
            report["status"] = "failed"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    sys.exit(main())
