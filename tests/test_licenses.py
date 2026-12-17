# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreateLicense, RevokeLicense, SignOfflineLicense

from perseid_mock import call, decode, mock


class LicensesTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"auto_issued":false,"created_at":"2023-12-31T23:59:59.999-05:30","customer":{"id":"customer_id_41","name":"sample"},"delivery":"online","ephemeral_hours":-2147483648,"has_activation_code":true,"id":"license_id_78","instance_id":"sample","last_refreshed_at":"2023-12-31T23:59:59.999-05:30","metadata":{"alpha":"sample"},"revoked_at":"2023-12-31T23:59:59.999-05:30","revoked_immediately":false,"status":"revoked","subscription":{"id":"subscription_id_8"},"validity_days":-123456789}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.licenses.list)
        self.assertEqual(requests, ["GET /api/v2/licenses"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"auto_issued":false,"created_at":"2024-03-15T10:30:45.123+02:00","customer":{"id":"customer_id_19","name":"sample"},"delivery":"offline","ephemeral_hours":-2147483648,"has_activation_code":true,"id":"license_id_13","instance_id":"sample","last_refreshed_at":"2023-12-31T23:59:59.999-05:30","metadata":{"alpha":"sample"},"revoked_at":"2023-12-31T23:59:59.999-05:30","revoked_immediately":true,"status":"pending","subscription":{"id":"subscription_id_88"},"validity_days":-123456789}',
        )
        call(client.licenses.create, body=decode(CreateLicense, "{}"))
        self.assertEqual(requests, ["POST /api/v2/licenses"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"auto_issued":false,"created_at":"2024-03-15T10:30:45.123+02:00","customer":{"id":"customer_id_19","name":"sample"},"delivery":"offline","ephemeral_hours":-2147483648,"has_activation_code":true,"id":"license_id_13","instance_id":"sample","last_refreshed_at":"2023-12-31T23:59:59.999-05:30","metadata":{"alpha":"sample"},"revoked_at":"2023-12-31T23:59:59.999-05:30","revoked_immediately":true,"status":"pending","subscription":{"id":"subscription_id_88"},"validity_days":-123456789}',
        )
        call(client.licenses.retrieve, "id")
        self.assertEqual(requests, ["GET /api/v2/licenses/id"])

    def test_retrieve_activation_code(self) -> None:
        client, requests = mock(200, "application/json", '{"activation_code":"sample"}')
        call(client.licenses.retrieve_activation_code, "id")
        self.assertEqual(requests, ["GET /api/v2/licenses/id/activation-code"])

    def test_revoke(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"auto_issued":false,"created_at":"2024-03-15T10:30:45.123+02:00","customer":{"id":"customer_id_19","name":"sample"},"delivery":"offline","ephemeral_hours":-2147483648,"has_activation_code":true,"id":"license_id_13","instance_id":"sample","last_refreshed_at":"2023-12-31T23:59:59.999-05:30","metadata":{"alpha":"sample"},"revoked_at":"2023-12-31T23:59:59.999-05:30","revoked_immediately":true,"status":"pending","subscription":{"id":"subscription_id_88"},"validity_days":-123456789}',
        )
        call(client.licenses.revoke, "id", body=decode(RevokeLicense, "{}"))
        self.assertEqual(requests, ["POST /api/v2/licenses/id/revoke"])

    def test_sign_offline(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"license":{"auto_issued":false,"created_at":"2023-12-31T23:59:59.999-05:30","customer":{"id":"customer_id_41","name":"sample"},"delivery":"online","ephemeral_hours":-2147483648,"has_activation_code":true,"id":"license_id_78","instance_id":"sample","last_refreshed_at":"2023-12-31T23:59:59.999-05:30","metadata":{"alpha":"sample"},"revoked_at":"2023-12-31T23:59:59.999-05:30","revoked_immediately":false,"status":"revoked","subscription":{"id":"subscription_id_8"},"validity_days":-123456789},"offline_license":"sample"}',
        )
        call(client.licenses.sign_offline, "id", body=decode(SignOfflineLicense, "{}"))
        self.assertEqual(requests, ["POST /api/v2/licenses/id/sign-offline"])

    def test_list_signing_keys(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"endpoints":{"activate_url":"sample","events_url":"sample","jwks_url":"sample","refresh_url":"sample"},"keys":[{"created_at":"2023-12-31T23:59:59.999-05:30","kid":"sample","public_key_pem":"sample","retired_at":"2024-03-15T10:30:45.123+02:00","status":"active"}]}',
        )
        call(client.licenses.list_signing_keys)
        self.assertEqual(requests, ["GET /api/v2/licensing/signing-keys"])
