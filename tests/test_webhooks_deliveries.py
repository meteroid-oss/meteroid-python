# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from perseid_mock import call, mock


class WebhooksDeliveriesTest(unittest.TestCase):
    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"attempts":-2147483648,"created_at":"2023-12-31T23:59:59.999-05:30","endpoint":"webhook_endpoint_id_44","event":"event_id_47","event_type":"sample","id":"webhook_delivery_id_13","manual":true,"status":"in_flight"}',
        )
        call(client.webhooks.deliveries.retrieve, "id")
        self.assertEqual(requests, ["GET /api/v2/webhooks/deliveries/id"])

    def test_resend(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"attempts":-2147483648,"created_at":"2023-12-31T23:59:59.999-05:30","endpoint":"webhook_endpoint_id_44","event":"event_id_47","event_type":"sample","id":"webhook_delivery_id_13","manual":true,"status":"in_flight"}',
        )
        call(client.webhooks.deliveries.resend, "id")
        self.assertEqual(requests, ["POST /api/v2/webhooks/deliveries/id/resend"])
