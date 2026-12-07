# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreateRetentionOffer, UpdateRetentionOffer

from perseid_mock import call, decode, mock


class CancellationFlowRetentionOffersTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"archived":false,"archived_at":"2023-12-31T23:59:59.999-05:30","coupon":{"code":"sample","id":"coupon_id_41"},"created_at":"2024-03-15T10:30:45.123+02:00","description":"sample","id":"retention_offer_id_0","kind":"contact","offer":{"code":"sample","id":"offer_id_67","name":"sample"},"plan":{"code":"sample","id":"plan_id_12"},"title":"sample","unavailable":false,"updated_at":"2023-12-31T23:59:59.999-05:30"}]}',
        )
        call(client.cancellation_flow.retention_offers.list)
        self.assertEqual(requests, ["GET /api/v2/retention-offers"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"archived_at":"2024-03-15T10:30:45.123+02:00","coupon":{"code":"sample","id":"coupon_id_19"},"created_at":"2024-03-15T10:30:45.123+02:00","description":"sample","id":"retention_offer_id_90","kind":"plan_change","offer":{"code":"sample","id":"offer_id_50","name":"sample"},"plan":{"code":"sample","id":"plan_id_5"},"title":"sample","unavailable":false,"updated_at":"2024-03-15T10:30:45.123+02:00"}',
        )
        call(
            client.cancellation_flow.retention_offers.create,
            body=decode(
                CreateRetentionOffer, '{"kind":"catalog_offer","title":"sample"}'
            ),
        )
        self.assertEqual(requests, ["POST /api/v2/retention-offers"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"archived_at":"2024-03-15T10:30:45.123+02:00","coupon":{"code":"sample","id":"coupon_id_19"},"created_at":"2024-03-15T10:30:45.123+02:00","description":"sample","id":"retention_offer_id_90","kind":"plan_change","offer":{"code":"sample","id":"offer_id_50","name":"sample"},"plan":{"code":"sample","id":"plan_id_5"},"title":"sample","unavailable":false,"updated_at":"2024-03-15T10:30:45.123+02:00"}',
        )
        call(client.cancellation_flow.retention_offers.retrieve, "id")
        self.assertEqual(requests, ["GET /api/v2/retention-offers/id"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"archived_at":"2024-03-15T10:30:45.123+02:00","coupon":{"code":"sample","id":"coupon_id_19"},"created_at":"2024-03-15T10:30:45.123+02:00","description":"sample","id":"retention_offer_id_90","kind":"plan_change","offer":{"code":"sample","id":"offer_id_50","name":"sample"},"plan":{"code":"sample","id":"plan_id_5"},"title":"sample","unavailable":false,"updated_at":"2024-03-15T10:30:45.123+02:00"}',
        )
        call(
            client.cancellation_flow.retention_offers.update,
            "id",
            body=decode(UpdateRetentionOffer, "{}"),
        )
        self.assertEqual(requests, ["PATCH /api/v2/retention-offers/id"])

    def test_archive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"archived_at":"2024-03-15T10:30:45.123+02:00","coupon":{"code":"sample","id":"coupon_id_19"},"created_at":"2024-03-15T10:30:45.123+02:00","description":"sample","id":"retention_offer_id_90","kind":"plan_change","offer":{"code":"sample","id":"offer_id_50","name":"sample"},"plan":{"code":"sample","id":"plan_id_5"},"title":"sample","unavailable":false,"updated_at":"2024-03-15T10:30:45.123+02:00"}',
        )
        call(client.cancellation_flow.retention_offers.archive, "id")
        self.assertEqual(requests, ["POST /api/v2/retention-offers/id/archive"])
