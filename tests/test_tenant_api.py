# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import UpdateTenant

from perseid_mock import call, decode, mock


class TenantApiTest(unittest.TestCase):
    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"available_currencies":["sample"],"currency":"sample","environment":"staging","id":"tenant_id_44","livemode":false,"name":"sample"}',
        )
        call(client.tenant_api.retrieve)
        self.assertEqual(requests, ["GET /api/v2/tenant"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"available_currencies":["sample"],"currency":"sample","environment":"staging","id":"tenant_id_44","livemode":false,"name":"sample"}',
        )
        call(client.tenant_api.update, body=decode(UpdateTenant, "{}"))
        self.assertEqual(requests, ["PATCH /api/v2/tenant"])
