# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from perseid_mock import call, mock


class PricingPagesTest(unittest.TestCase):
    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"cards":[{"free":false,"hide_price":true,"highlights":["sample"],"name":"sample","options":["sample"],"plan":{"code":"sample","id":"plan_id_49"},"popular":false,"sales_led":false}],"currencies":["sample"],"currency":"sample","family":{"code":"sample","id":"product_family_id_95"},"name":"sample","options":[{"alias":"sample","name":"sample"}]}',
        )
        call(client.pricing_pages.retrieve, "family")
        self.assertEqual(requests, ["GET /api/v2/pricing-pages/family"])
