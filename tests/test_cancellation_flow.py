# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CancellationReasonInput, UpdateRetentionSettings

from perseid_mock import call, decode, mock


class CancellationFlowTest(unittest.TestCase):
    def test_accept_offer(self) -> None:
        client, requests = mock(200, "application/json", "{}")
        call(client.cancellation_flow.accept_offer, "id")
        self.assertEqual(requests, ["POST /api/v2/cancellation-sessions/id/accept"])

    def test_confirm(self) -> None:
        client, requests = mock(
            200, "application/json", '{"effective_date":"1999-12-31"}'
        )
        call(client.cancellation_flow.confirm, "id")
        self.assertEqual(requests, ["POST /api/v2/cancellation-sessions/id/confirm"])

    def test_submit_reason(self) -> None:
        client, requests = mock(200, "application/json", "{}")
        call(
            client.cancellation_flow.submit_reason,
            "id",
            body=decode(CancellationReasonInput, '{"reason":"sample"}'),
        )
        self.assertEqual(requests, ["POST /api/v2/cancellation-sessions/id/reason"])

    def test_retrieve_settings(self) -> None:
        client, requests = mock(
            200, "application/json", '{"enabled":false,"offer_cooldown_days":123456789}'
        )
        call(client.cancellation_flow.retrieve_settings)
        self.assertEqual(requests, ["GET /api/v2/retention-settings"])

    def test_update_settings(self) -> None:
        client, requests = mock(
            200, "application/json", '{"enabled":false,"offer_cooldown_days":123456789}'
        )
        call(
            client.cancellation_flow.update_settings,
            body=decode(UpdateRetentionSettings, "{}"),
        )
        self.assertEqual(requests, ["PATCH /api/v2/retention-settings"])

    def test_start(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"enabled":false,"reasons":[{"id":"sample","label":"sample"}]}',
        )
        call(client.cancellation_flow.start, "id_or_external_id")
        self.assertEqual(
            requests, ["POST /api/v2/subscriptions/id_or_external_id/cancellation-flow"]
        )
