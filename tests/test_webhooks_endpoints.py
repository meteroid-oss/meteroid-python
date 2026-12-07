# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreateWebhookEndpoint, UpdateWebhookEndpoint

from perseid_mock import call, decode, mock


class WebhooksEndpointsTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"archived":false,"consecutive_failures":2147483647,"created_at":"2023-12-31T23:59:59.999-05:30","disabled":true,"event_types":["plan.published"],"headers":[{"name":"sample","sensitive":true,"set":true}],"id":"webhook_endpoint_id_39","max_in_flight":-2147483648,"needs_setup":false,"url":"sample"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.webhooks.endpoints.list)
        self.assertEqual(requests, ["GET /api/v2/webhooks/endpoints"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"consecutive_failures":123456789,"created_at":"2023-12-31T23:59:59.999-05:30","disabled":false,"event_types":["wallet.auto_top_up_cap_reached"],"headers":[{"name":"sample","sensitive":false,"set":false}],"id":"webhook_endpoint_id_1","max_in_flight":-2147483648,"needs_setup":false,"url":"sample","secret":"sample"}',
        )
        call(
            client.webhooks.endpoints.create,
            body=decode(CreateWebhookEndpoint, '{"url":"sample"}'),
        )
        self.assertEqual(requests, ["POST /api/v2/webhooks/endpoints"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"consecutive_failures":123456789,"created_at":"2023-12-31T23:59:59.999-05:30","disabled":false,"event_types":["wallet.auto_top_up_cap_reached"],"headers":[{"name":"sample","sensitive":false,"set":false}],"id":"webhook_endpoint_id_1","max_in_flight":-2147483648,"needs_setup":false,"url":"sample"}',
        )
        call(client.webhooks.endpoints.retrieve, "id")
        self.assertEqual(requests, ["GET /api/v2/webhooks/endpoints/id"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"consecutive_failures":123456789,"created_at":"2023-12-31T23:59:59.999-05:30","disabled":false,"event_types":["wallet.auto_top_up_cap_reached"],"headers":[{"name":"sample","sensitive":false,"set":false}],"id":"webhook_endpoint_id_1","max_in_flight":-2147483648,"needs_setup":false,"url":"sample"}',
        )
        call(
            client.webhooks.endpoints.update,
            "id",
            body=decode(UpdateWebhookEndpoint, "{}"),
        )
        self.assertEqual(requests, ["PATCH /api/v2/webhooks/endpoints/id"])

    def test_archive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"consecutive_failures":123456789,"created_at":"2023-12-31T23:59:59.999-05:30","disabled":false,"event_types":["wallet.auto_top_up_cap_reached"],"headers":[{"name":"sample","sensitive":false,"set":false}],"id":"webhook_endpoint_id_1","max_in_flight":-2147483648,"needs_setup":false,"url":"sample"}',
        )
        call(client.webhooks.endpoints.archive, "id")
        self.assertEqual(requests, ["POST /api/v2/webhooks/endpoints/id/archive"])

    def test_list_deliveries(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"attempts":-123456789,"created_at":"2024-03-15T10:30:45.123+02:00","endpoint":"webhook_endpoint_id_90","event":"event_id_67","event_type":"sample","id":"webhook_delivery_id_78","manual":false,"status":"succeeded"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.webhooks.endpoints.list_deliveries, "id")
        self.assertEqual(requests, ["GET /api/v2/webhooks/endpoints/id/deliveries"])

    def test_rotate_secret(self) -> None:
        client, requests = mock(200, "application/json", '{"secret":"sample"}')
        call(client.webhooks.endpoints.rotate_secret, "id")
        self.assertEqual(requests, ["POST /api/v2/webhooks/endpoints/id/rotate-secret"])

    def test_retrieve_secret(self) -> None:
        client, requests = mock(200, "application/json", '{"secret":"sample"}')
        call(client.webhooks.endpoints.retrieve_secret, "id")
        self.assertEqual(requests, ["GET /api/v2/webhooks/endpoints/id/secret"])

    def test_test(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"attempts":-2147483648,"created_at":"2023-12-31T23:59:59.999-05:30","endpoint":"webhook_endpoint_id_44","event":"event_id_47","event_type":"sample","id":"webhook_delivery_id_13","manual":true,"status":"in_flight"}',
        )
        call(client.webhooks.endpoints.test, "id")
        self.assertEqual(requests, ["POST /api/v2/webhooks/endpoints/id/test"])
