# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import PutResource

from perseid_mock import call, decode, mock


class ResourcesTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"archived":false,"attributes":{"alpha":"sample"},"id":"resource_id_2","key":"sample","type":{"code":"sample","id":"resource_type_id_60"}}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.resources.list, "id_or_external_id")
        self.assertEqual(
            requests, ["GET /api/v2/customers/id_or_external_id/resources"]
        )

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"attributes":{"alpha":"sample"},"id":"resource_id_79","key":"sample","type":{"code":"sample","id":"resource_type_id_24"}}',
        )
        call(client.resources.retrieve, "id_or_external_id", "type", "key")
        self.assertEqual(
            requests, ["GET /api/v2/customers/id_or_external_id/resources/type/key"]
        )

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"attributes":{"alpha":"sample"},"id":"resource_id_79","key":"sample","type":{"code":"sample","id":"resource_type_id_24"}}',
        )
        call(
            client.resources.update,
            "id_or_external_id",
            "type",
            "key",
            body=decode(PutResource, "{}"),
        )
        self.assertEqual(
            requests, ["PUT /api/v2/customers/id_or_external_id/resources/type/key"]
        )

    def test_delete(self) -> None:
        client, requests = mock(204, None, "")
        call(client.resources.delete, "id_or_external_id", "type", "key")
        self.assertEqual(
            requests, ["DELETE /api/v2/customers/id_or_external_id/resources/type/key"]
        )

    def test_archive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"attributes":{"alpha":"sample"},"id":"resource_id_79","key":"sample","type":{"code":"sample","id":"resource_type_id_24"}}',
        )
        call(client.resources.archive, "id_or_external_id", "type", "key")
        self.assertEqual(
            requests,
            ["POST /api/v2/customers/id_or_external_id/resources/type/key/archive"],
        )

    def test_unarchive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"attributes":{"alpha":"sample"},"id":"resource_id_79","key":"sample","type":{"code":"sample","id":"resource_type_id_24"}}',
        )
        call(client.resources.unarchive, "id_or_external_id", "type", "key")
        self.assertEqual(
            requests,
            ["POST /api/v2/customers/id_or_external_id/resources/type/key/unarchive"],
        )
