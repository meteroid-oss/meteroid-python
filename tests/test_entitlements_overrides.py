# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreateEntitlementOverride, UpdateEntitlementOverride

from perseid_mock import call, decode, mock


class EntitlementsOverridesTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"created_at":"2023-12-31T23:59:59.999-05:30","effect":"cap_at","feature":"sample","id":"entitlement_id_78","level":"resource_type","owner":{"id":"sample","type":"quote"},"updated_at":"2024-03-15T10:30:45.123+02:00","value":{"type":"on"}}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.entitlements.overrides.list, "id_or_external_id")
        self.assertEqual(
            requests, ["GET /api/v2/customers/id_or_external_id/entitlement-overrides"]
        )

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"cap_at","feature":"sample","id":"entitlement_id_13","level":"customer","owner":{"id":"sample","type":"plan"},"updated_at":"2023-12-31T23:59:59.999-05:30","value":{"type":"on"}}',
        )
        call(
            client.entitlements.overrides.create,
            "id_or_external_id",
            body=decode(
                CreateEntitlementOverride, '{"feature":"sample","value":{"type":"on"}}'
            ),
        )
        self.assertEqual(
            requests, ["POST /api/v2/customers/id_or_external_id/entitlement-overrides"]
        )

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"cap_at","feature":"sample","id":"entitlement_id_13","level":"customer","owner":{"id":"sample","type":"plan"},"updated_at":"2023-12-31T23:59:59.999-05:30","value":{"type":"on"}}',
        )
        call(client.entitlements.overrides.retrieve, "id_or_external_id", "id")
        self.assertEqual(
            requests,
            ["GET /api/v2/customers/id_or_external_id/entitlement-overrides/id"],
        )

    def test_delete(self) -> None:
        client, requests = mock(204, None, "")
        call(client.entitlements.overrides.delete, "id_or_external_id", "id")
        self.assertEqual(
            requests,
            ["DELETE /api/v2/customers/id_or_external_id/entitlement-overrides/id"],
        )

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"cap_at","feature":"sample","id":"entitlement_id_13","level":"customer","owner":{"id":"sample","type":"plan"},"updated_at":"2023-12-31T23:59:59.999-05:30","value":{"type":"on"}}',
        )
        call(
            client.entitlements.overrides.update,
            "id_or_external_id",
            "id",
            body=decode(UpdateEntitlementOverride, "{}"),
        )
        self.assertEqual(
            requests,
            ["PATCH /api/v2/customers/id_or_external_id/entitlement-overrides/id"],
        )
