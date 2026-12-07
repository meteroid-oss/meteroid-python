# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from perseid_mock import call, mock


class CreditsTest(unittest.TestCase):
    def test_list_ledger(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"amount":-9007199254740993,"applies_to":"usage","balance_after":9007199254740993,"effective_at":"2023-12-31T23:59:59.999-05:30","grant":"credit_grant_id_67","id":"ledger_entry_id_39","reason":"sample","recorded_at":"2023-12-31T23:59:59.999-05:30","sequence":9007199254740993,"type":"credit"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.credits.list_ledger, "id_or_external_id")
        self.assertEqual(
            requests, ["GET /api/v2/customers/id_or_external_id/credit-ledger"]
        )
