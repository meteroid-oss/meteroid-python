# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from perseid_mock import call, mock


class WebhooksEventsTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"type":"addon.archived","api_version":"sample","created_at":"2023-12-31T23:59:59.999-05:30","data":{"archived":false,"charge":{"product":"sample"},"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","entitlements":[{"created_at":"2023-12-31T23:59:59.999-05:30","effect":"raise_to","feature":"sample","id":"entitlement_id_9","level":"resource_type","owner":{"id":"sample","type":"plan"},"updated_at":"2024-03-15T10:30:45.123+02:00","value":{"type":"on"}}],"id":"add_on_id_35","name":"sample","self_serviceable":false},"id":"event_id_90"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.webhooks.events.list)
        self.assertEqual(requests, ["GET /api/v2/webhooks/events"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"type":"addon.archived","api_version":"sample","created_at":"2024-03-15T10:30:45.123+02:00","data":{"archived":true,"charge":{"product":"sample"},"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","entitlements":[{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"raise_to","feature":"sample","id":"entitlement_id_12","level":"resource_type","owner":{"id":"sample","type":"feature"},"updated_at":"2024-03-15T10:30:45.123+02:00","value":{"type":"on"}}],"id":"add_on_id_73","name":"sample","self_serviceable":true},"id":"event_id_44"}',
        )
        call(client.webhooks.events.retrieve, "id")
        self.assertEqual(requests, ["GET /api/v2/webhooks/events/id"])
