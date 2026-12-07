# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreateProductFamily, UpdateProductFamily

from perseid_mock import call, decode, mock


class ProductFamiliesTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"archived":false,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","id":"product_family_id_90","name":"sample"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.product_families.list)
        self.assertEqual(requests, ["GET /api/v2/product-families"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","id":"product_family_id_44","name":"sample"}',
        )
        call(
            client.product_families.create,
            body=decode(CreateProductFamily, '{"name":"sample"}'),
        )
        self.assertEqual(requests, ["POST /api/v2/product-families"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","id":"product_family_id_44","name":"sample"}',
        )
        call(client.product_families.retrieve, "id_or_code")
        self.assertEqual(requests, ["GET /api/v2/product-families/id_or_code"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","id":"product_family_id_44","name":"sample"}',
        )
        call(
            client.product_families.update,
            "id_or_code",
            body=decode(UpdateProductFamily, "{}"),
        )
        self.assertEqual(requests, ["PATCH /api/v2/product-families/id_or_code"])

    def test_archive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","id":"product_family_id_44","name":"sample"}',
        )
        call(client.product_families.archive, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/product-families/id_or_code/archive"])

    def test_unarchive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","id":"product_family_id_44","name":"sample"}',
        )
        call(client.product_families.unarchive, "id_or_code")
        self.assertEqual(
            requests, ["POST /api/v2/product-families/id_or_code/unarchive"]
        )
