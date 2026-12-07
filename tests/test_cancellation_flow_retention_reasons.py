# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import (
    CreateRetentionReason,
    ReorderRetentionReasons,
    UpdateRetentionReason,
)

from perseid_mock import call, decode, mock


class CancellationFlowRetentionReasonsTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"archived":false,"archived_at":"2023-12-31T23:59:59.999-05:30","created_at":"2024-03-15T10:30:45.123+02:00","id":"retention_reason_id_90","label":"sample","offer":"retention_offer_id_0","position":2147483647,"updated_at":"2023-12-31T23:59:59.999-05:30"}]}',
        )
        call(client.cancellation_flow.retention_reasons.list)
        self.assertEqual(requests, ["GET /api/v2/retention-reasons"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"archived_at":"2024-03-15T10:30:45.123+02:00","created_at":"2023-12-31T23:59:59.999-05:30","id":"retention_reason_id_44","label":"sample","offer":"retention_offer_id_90","position":-123456789,"updated_at":"2024-03-15T10:30:45.123+02:00"}',
        )
        call(
            client.cancellation_flow.retention_reasons.create,
            body=decode(CreateRetentionReason, '{"label":"sample"}'),
        )
        self.assertEqual(requests, ["POST /api/v2/retention-reasons"])

    def test_reorder(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"archived":false,"archived_at":"2023-12-31T23:59:59.999-05:30","created_at":"2024-03-15T10:30:45.123+02:00","id":"retention_reason_id_90","label":"sample","offer":"retention_offer_id_0","position":2147483647,"updated_at":"2023-12-31T23:59:59.999-05:30"}]}',
        )
        call(
            client.cancellation_flow.retention_reasons.reorder,
            body=decode(ReorderRetentionReasons, '{"ids":["sample"]}'),
        )
        self.assertEqual(requests, ["POST /api/v2/retention-reasons/reorder"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"archived_at":"2024-03-15T10:30:45.123+02:00","created_at":"2023-12-31T23:59:59.999-05:30","id":"retention_reason_id_44","label":"sample","offer":"retention_offer_id_90","position":-123456789,"updated_at":"2024-03-15T10:30:45.123+02:00"}',
        )
        call(client.cancellation_flow.retention_reasons.retrieve, "id")
        self.assertEqual(requests, ["GET /api/v2/retention-reasons/id"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"archived_at":"2024-03-15T10:30:45.123+02:00","created_at":"2023-12-31T23:59:59.999-05:30","id":"retention_reason_id_44","label":"sample","offer":"retention_offer_id_90","position":-123456789,"updated_at":"2024-03-15T10:30:45.123+02:00"}',
        )
        call(
            client.cancellation_flow.retention_reasons.update,
            "id",
            body=decode(UpdateRetentionReason, "{}"),
        )
        self.assertEqual(requests, ["PATCH /api/v2/retention-reasons/id"])

    def test_archive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"archived_at":"2024-03-15T10:30:45.123+02:00","created_at":"2023-12-31T23:59:59.999-05:30","id":"retention_reason_id_44","label":"sample","offer":"retention_offer_id_90","position":-123456789,"updated_at":"2024-03-15T10:30:45.123+02:00"}',
        )
        call(client.cancellation_flow.retention_reasons.archive, "id")
        self.assertEqual(requests, ["POST /api/v2/retention-reasons/id/archive"])
