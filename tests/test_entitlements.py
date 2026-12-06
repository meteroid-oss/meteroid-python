# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CheckEntitlement

from perseid_mock import call, decode, mock


class EntitlementsTest(unittest.TestCase):
    def test_list_for_customer(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"attributes_ignored":["sample"],"entitlements":[{"custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"feature":{"code":"sample","id":"feature_id_84"},"included_by":"customer","levels":[{"level":"resource_type","primary":true}],"name":"sample","type":"value"}],"etag":"sample","warnings":["sample"]}',
        )
        call(client.entitlements.list_for_customer, "id_or_external_id")
        self.assertEqual(
            requests, ["GET /api/v2/customers/id_or_external_id/entitlements"]
        )

    def test_check(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"allowed":false,"as_of":"2024-03-15T10:30:45.123+02:00","attributes_ignored":["sample"],"feature":{"code":"sample","id":"feature_id_95"},"in_overage":true,"levels":[{"allowed":true,"in_overage":true,"level":"customer","near_limit":false,"primary":false}],"near_limit":false,"usage_source":"live","warnings":["sample"]}',
        )
        call(
            client.entitlements.check,
            "id_or_external_id",
            body=decode(CheckEntitlement, '{"feature":"sample"}'),
        )
        self.assertEqual(
            requests, ["POST /api/v2/customers/id_or_external_id/entitlements/check"]
        )

    def test_retrieve_for_customer(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"feature":{"code":"sample","id":"feature_id_19"},"included_by":"customer","levels":[{"level":"resource_type","primary":false}],"name":"sample","type":"limit","warnings":["sample"]}',
        )
        call(client.entitlements.retrieve_for_customer, "id_or_external_id", "feature")
        self.assertEqual(
            requests, ["GET /api/v2/customers/id_or_external_id/entitlements/feature"]
        )

    def test_check_by_query(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"allowed":false,"as_of":"2024-03-15T10:30:45.123+02:00","attributes_ignored":["sample"],"feature":{"code":"sample","id":"feature_id_95"},"in_overage":true,"levels":[{"allowed":true,"in_overage":true,"level":"customer","near_limit":false,"primary":false}],"near_limit":false,"usage_source":"live","warnings":["sample"]}',
        )
        call(client.entitlements.check_by_query, "id_or_external_id", "feature")
        self.assertEqual(
            requests,
            ["GET /api/v2/customers/id_or_external_id/entitlements/feature/check"],
        )

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"cap_at","feature":"sample","id":"entitlement_id_13","level":"customer","owner":{"id":"sample","type":"plan"},"updated_at":"2023-12-31T23:59:59.999-05:30","value":{"type":"on"}}',
        )
        call(client.entitlements.retrieve, "id")
        self.assertEqual(requests, ["GET /api/v2/entitlements/id"])

    def test_list_history(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"created_at":"2023-12-31T23:59:59.999-05:30","effect":"cap_at","feature":"sample","id":"entitlement_id_78","level":"resource_type","owner":{"id":"sample","type":"quote"},"updated_at":"2024-03-15T10:30:45.123+02:00","value":{"type":"on"}}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.entitlements.list_history, "id")
        self.assertEqual(requests, ["GET /api/v2/entitlements/id/history"])

    def test_list_for_subscription(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"feature":{"code":"sample","id":"feature_id_41"},"level":"customer","name":"sample","type":"limit"}]}',
        )
        call(client.entitlements.list_for_subscription, "id_or_external_id")
        self.assertEqual(
            requests, ["GET /api/v2/subscriptions/id_or_external_id/entitlements"]
        )

    def test_retrieve_for_subscription(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"feature":{"code":"sample","id":"feature_id_41"},"level":"customer","name":"sample","type":"limit"}]}',
        )
        call(
            client.entitlements.retrieve_for_subscription,
            "id_or_external_id",
            "feature",
        )
        self.assertEqual(
            requests,
            ["GET /api/v2/subscriptions/id_or_external_id/entitlements/feature"],
        )
