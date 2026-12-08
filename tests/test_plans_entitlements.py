# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreatePlanEntitlement, UpdatePlanEntitlement

from perseid_mock import call, decode, mock


class PlansEntitlementsTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"created_at":"2023-12-31T23:59:59.999-05:30","effect":"cap_at","feature":"sample","id":"entitlement_id_78","level":"resource_type","owner":{"id":"sample","type":"quote"},"updated_at":"2024-03-15T10:30:45.123+02:00","value":{"type":"on"}}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.plans.entitlements.list, "id_or_code")
        self.assertEqual(requests, ["GET /api/v2/plans/id_or_code/entitlements"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"cap_at","feature":"sample","id":"entitlement_id_13","level":"customer","owner":{"id":"sample","type":"plan"},"updated_at":"2023-12-31T23:59:59.999-05:30","value":{"type":"on"}}',
        )
        call(
            client.plans.entitlements.create,
            "id_or_code",
            body=decode(
                CreatePlanEntitlement, '{"feature":"sample","value":{"type":"on"}}'
            ),
        )
        self.assertEqual(requests, ["POST /api/v2/plans/id_or_code/entitlements"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"cap_at","feature":"sample","id":"entitlement_id_13","level":"customer","owner":{"id":"sample","type":"plan"},"updated_at":"2023-12-31T23:59:59.999-05:30","value":{"type":"on"}}',
        )
        call(client.plans.entitlements.retrieve, "id_or_code", "id")
        self.assertEqual(requests, ["GET /api/v2/plans/id_or_code/entitlements/id"])

    def test_delete(self) -> None:
        client, requests = mock(204, None, "")
        call(client.plans.entitlements.delete, "id_or_code", "id")
        self.assertEqual(requests, ["DELETE /api/v2/plans/id_or_code/entitlements/id"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"cap_at","feature":"sample","id":"entitlement_id_13","level":"customer","owner":{"id":"sample","type":"plan"},"updated_at":"2023-12-31T23:59:59.999-05:30","value":{"type":"on"}}',
        )
        call(
            client.plans.entitlements.update,
            "id_or_code",
            "id",
            body=decode(UpdatePlanEntitlement, "{}"),
        )
        self.assertEqual(requests, ["PATCH /api/v2/plans/id_or_code/entitlements/id"])
