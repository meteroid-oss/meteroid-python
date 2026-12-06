# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreateResourceType, UpdateResourceType

from perseid_mock import call, decode, mock


class ResourceTypesTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"archived":false,"attributes":{"alpha":["sample"]},"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","id":"resource_type_id_0","keys":["sample"],"name":"sample","plural_name":"sample"}]}',
        )
        call(client.resource_types.list)
        self.assertEqual(requests, ["GET /api/v2/resource-types"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"attributes":{"alpha":["sample"]},"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","id":"resource_type_id_90","keys":["sample"],"name":"sample","plural_name":"sample"}',
        )
        call(
            client.resource_types.create,
            body=decode(
                CreateResourceType,
                '{"code":"sample","keys":["sample"],"name":"sample","plural_name":"sample"}',
            ),
        )
        self.assertEqual(requests, ["POST /api/v2/resource-types"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"attributes":{"alpha":["sample"]},"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","id":"resource_type_id_90","keys":["sample"],"name":"sample","plural_name":"sample"}',
        )
        call(client.resource_types.retrieve, "id_or_code")
        self.assertEqual(requests, ["GET /api/v2/resource-types/id_or_code"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"attributes":{"alpha":["sample"]},"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","id":"resource_type_id_90","keys":["sample"],"name":"sample","plural_name":"sample"}',
        )
        call(
            client.resource_types.update,
            "id_or_code",
            body=decode(UpdateResourceType, "{}"),
        )
        self.assertEqual(requests, ["PATCH /api/v2/resource-types/id_or_code"])

    def test_archive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"attributes":{"alpha":["sample"]},"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","id":"resource_type_id_90","keys":["sample"],"name":"sample","plural_name":"sample"}',
        )
        call(client.resource_types.archive, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/resource-types/id_or_code/archive"])

    def test_unarchive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"attributes":{"alpha":["sample"]},"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","id":"resource_type_id_90","keys":["sample"],"name":"sample","plural_name":"sample"}',
        )
        call(client.resource_types.unarchive, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/resource-types/id_or_code/unarchive"])
