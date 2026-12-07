# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from perseid_mock import call, mock


class MeTest(unittest.TestCase):
    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"instance":{"edition":"oss"},"key":{"created_at":"2023-12-31T23:59:59.999-05:30","id":"api_token_id_5","kind":"secret_key","name":"sample"},"organization":{"id":"organization_id_56","name":"sample"},"tenant":{"currency":"sample","environment":"development","id":"tenant_id_30","livemode":true,"name":"sample"}}',
        )
        call(client.me.retrieve)
        self.assertEqual(requests, ["GET /api/v2/me"])
