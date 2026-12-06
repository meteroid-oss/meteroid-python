# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreateConnectedAccount, CreateOnboardingLink

from perseid_mock import call, decode, mock


class ConnectedAccountsTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"connected_organization":"organization_id_9","connected_tenant":"tenant_id_39","created_at":"2024-03-15T10:30:45.123+02:00","id":"connected_account_id_90","invitation":{"country":"country_code_95","email":"alice@example.com","organization_name":"sample"},"metadata":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"onboarding_completed_at":"2024-03-15T10:30:45.123+02:00","onboarding_mode":"full","platform_customer":{"id":"customer_id_12","name":"sample"},"revoked_at":"2023-12-31T23:59:59.999-05:30","status":"suspended","type":"express"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.connected_accounts.list)
        self.assertEqual(requests, ["GET /api/v2/connected-accounts"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"connected_organization":"organization_id_35","connected_tenant":"tenant_id_0","created_at":"2023-12-31T23:59:59.999-05:30","id":"connected_account_id_44","invitation":{"country":"country_code_78","email":"alice@example.com","organization_name":"sample"},"metadata":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"onboarding_completed_at":"2023-12-31T23:59:59.999-05:30","onboarding_mode":"express","platform_customer":{"id":"customer_id_5","name":"sample"},"revoked_at":"2024-03-15T10:30:45.123+02:00","status":"active","type":"standard","onboarding_link":{"expires_at":"2024-03-15T10:30:45.123+02:00","url":"sample"}}',
        )
        call(
            client.connected_accounts.create, body=decode(CreateConnectedAccount, "{}")
        )
        self.assertEqual(requests, ["POST /api/v2/connected-accounts"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"connected_organization":"organization_id_35","connected_tenant":"tenant_id_0","created_at":"2023-12-31T23:59:59.999-05:30","id":"connected_account_id_44","invitation":{"country":"country_code_78","email":"alice@example.com","organization_name":"sample"},"metadata":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"onboarding_completed_at":"2023-12-31T23:59:59.999-05:30","onboarding_mode":"express","platform_customer":{"id":"customer_id_5","name":"sample"},"revoked_at":"2024-03-15T10:30:45.123+02:00","status":"active","type":"standard"}',
        )
        call(client.connected_accounts.retrieve, "id")
        self.assertEqual(requests, ["GET /api/v2/connected-accounts/id"])

    def test_disconnect(self) -> None:
        client, requests = mock(204, None, "")
        call(client.connected_accounts.disconnect, "id")
        self.assertEqual(requests, ["DELETE /api/v2/connected-accounts/id"])

    def test_create_onboarding_link(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"expires_at":"2023-12-31T23:59:59.999-05:30","url":"sample"}',
        )
        call(
            client.connected_accounts.create_onboarding_link,
            "id",
            body=decode(CreateOnboardingLink, "{}"),
        )
        self.assertEqual(
            requests, ["POST /api/v2/connected-accounts/id/onboarding-links"]
        )
