# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreateEntitlementsRequest

from perseid_mock import call, decode, mock


class ProductsEntitlementsTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"feature":{"code":"sample","id":"feature_id_53","name":"sample"},"value":{"type":"BOOLEAN","enabled":false}}]}',
        )
        call(client.products.entitlements.list, "product_id")
        self.assertEqual(requests, ["GET /api/v1/products/product_id/entitlements"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"created_at":"2023-12-31T23:59:59.999-05:30","effect":"RAISE_TO","feature_id":"feature_id_67","id":"entitlement_id_0","level":"FEATURE","updated_at":"2023-12-31T23:59:59.999-05:30","value":{"type":"BOOLEAN","enabled":true}}]}',
        )
        call(
            client.products.entitlements.create,
            "product_id",
            body=decode(
                CreateEntitlementsRequest,
                '{"entitlements":[{"feature_id":"feature_id_2","value":{"type":"BOOLEAN","enabled":true}}]}',
            ),
        )
        self.assertEqual(requests, ["POST /api/v1/products/product_id/entitlements"])
