# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import UpdateWallet

from perseid_mock import call, decode, mock


class CreditsWalletsTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"credit_on_account":9007199254740993,"denies_at_zero":false,"low_balance_thresholds":[-9007199254740993],"subscription_credit":[{"credit_on_account":9007199254740993,"subscription":{"id":"subscription_id_80"}}],"upcoming_credit":-9007199254740993,"usage_at_zero":"follow_plan","usage_only_credit":-9007199254740993}]}',
        )
        call(client.credits.wallets.list, "id_or_external_id")
        self.assertEqual(requests, ["GET /api/v2/customers/id_or_external_id/wallets"])

    def test_check(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"allowed":false,"as_of":"2024-03-15T10:30:45.123+02:00","balance":-9007199254740993,"denies_at_zero":false,"exhausted":true,"lag_ms":-9007199254740993}',
        )
        call(client.credits.wallets.check, "id_or_external_id")
        self.assertEqual(
            requests, ["GET /api/v2/customers/id_or_external_id/wallets/check"]
        )

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"credit_on_account":9007199254740993,"denies_at_zero":true,"low_balance_thresholds":[-9007199254740993],"subscription_credit":[{"credit_on_account":-9007199254740993,"subscription":{"id":"subscription_id_62"}}],"upcoming_credit":-9007199254740993,"usage_at_zero":"follow_plan","usage_only_credit":-9007199254740993}',
        )
        call(client.credits.wallets.retrieve, "id_or_external_id", "wallet")
        self.assertEqual(
            requests, ["GET /api/v2/customers/id_or_external_id/wallets/wallet"]
        )

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"credit_on_account":9007199254740993,"denies_at_zero":true,"low_balance_thresholds":[-9007199254740993],"subscription_credit":[{"credit_on_account":-9007199254740993,"subscription":{"id":"subscription_id_62"}}],"upcoming_credit":-9007199254740993,"usage_at_zero":"follow_plan","usage_only_credit":-9007199254740993}',
        )
        call(
            client.credits.wallets.update,
            "id_or_external_id",
            "wallet",
            body=decode(UpdateWallet, "{}"),
        )
        self.assertEqual(
            requests, ["PATCH /api/v2/customers/id_or_external_id/wallets/wallet"]
        )
