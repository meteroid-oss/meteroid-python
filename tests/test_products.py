# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreateProduct, UpdateProduct

from perseid_mock import call, decode, mock


class ProductsTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"archived":false,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","entitlements":[{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"raise_to","feature":"sample","id":"entitlement_id_94","level":"resource_type","owner":{"id":"sample","type":"feature_everyone"},"updated_at":"2024-03-15T10:30:45.123+02:00","value":{"type":"on"}}],"family":{"code":"sample","id":"product_family_id_23"},"id":"product_id_47","name":"sample"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.products.list)
        self.assertEqual(requests, ["GET /api/v2/products"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","entitlements":[{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"set","feature":"sample","id":"entitlement_id_58","level":"resource_type","owner":{"id":"sample","type":"quote"},"updated_at":"2023-12-31T23:59:59.999-05:30","value":{"type":"on"}}],"family":{"code":"sample","id":"product_family_id_58"},"id":"product_id_99","name":"sample"}',
        )
        call(client.products.create, body=decode(CreateProduct, '{"name":"sample"}'))
        self.assertEqual(requests, ["POST /api/v2/products"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","entitlements":[{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"set","feature":"sample","id":"entitlement_id_58","level":"resource_type","owner":{"id":"sample","type":"quote"},"updated_at":"2023-12-31T23:59:59.999-05:30","value":{"type":"on"}}],"family":{"code":"sample","id":"product_family_id_58"},"id":"product_id_99","name":"sample"}',
        )
        call(client.products.retrieve, "id_or_code")
        self.assertEqual(requests, ["GET /api/v2/products/id_or_code"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","entitlements":[{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"set","feature":"sample","id":"entitlement_id_58","level":"resource_type","owner":{"id":"sample","type":"quote"},"updated_at":"2023-12-31T23:59:59.999-05:30","value":{"type":"on"}}],"family":{"code":"sample","id":"product_family_id_58"},"id":"product_id_99","name":"sample"}',
        )
        call(client.products.update, "id_or_code", body=decode(UpdateProduct, "{}"))
        self.assertEqual(requests, ["PATCH /api/v2/products/id_or_code"])

    def test_archive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","entitlements":[{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"set","feature":"sample","id":"entitlement_id_58","level":"resource_type","owner":{"id":"sample","type":"quote"},"updated_at":"2023-12-31T23:59:59.999-05:30","value":{"type":"on"}}],"family":{"code":"sample","id":"product_family_id_58"},"id":"product_id_99","name":"sample"}',
        )
        call(client.products.archive, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/products/id_or_code/archive"])

    def test_unarchive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","entitlements":[{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"set","feature":"sample","id":"entitlement_id_58","level":"resource_type","owner":{"id":"sample","type":"quote"},"updated_at":"2023-12-31T23:59:59.999-05:30","value":{"type":"on"}}],"family":{"code":"sample","id":"product_family_id_58"},"id":"product_id_99","name":"sample"}',
        )
        call(client.products.unarchive, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/products/id_or_code/unarchive"])
