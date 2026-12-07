# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreateSpendLimit, UpdateSpendLimit

from perseid_mock import call, decode, mock


class SpendLimitsTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"action":"stop","amount":-9007199254740993,"archived":true,"archived_at":"2024-03-15T10:30:45.123+02:00","created_at":"2024-03-15T10:30:45.123+02:00","currency":"sample","id":"spend_limit_id_25","notify_customer":false,"set_by":"customer","status":"reached","threshold_percents":["sample"],"updated_at":"2023-12-31T23:59:59.999-05:30","version":2147483647}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.spend_limits.list, "id_or_external_id")
        self.assertEqual(
            requests, ["GET /api/v2/customers/id_or_external_id/spend-limits"]
        )

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"action":"stop","amount":9007199254740993,"archived":false,"archived_at":"2024-03-15T10:30:45.123+02:00","created_at":"2024-03-15T10:30:45.123+02:00","currency":"sample","id":"spend_limit_id_40","notify_customer":false,"set_by":"customer","status":"reached","threshold_percents":["sample"],"updated_at":"2023-12-31T23:59:59.999-05:30","version":-2147483648}',
        )
        call(
            client.spend_limits.create,
            "id_or_external_id",
            body=decode(
                CreateSpendLimit, '{"amount":9007199254740993,"currency":"sample"}'
            ),
        )
        self.assertEqual(
            requests, ["POST /api/v2/customers/id_or_external_id/spend-limits"]
        )

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"action":"stop","amount":9007199254740993,"archived":false,"archived_at":"2024-03-15T10:30:45.123+02:00","created_at":"2024-03-15T10:30:45.123+02:00","currency":"sample","id":"spend_limit_id_40","notify_customer":false,"set_by":"customer","status":"reached","threshold_percents":["sample"],"updated_at":"2023-12-31T23:59:59.999-05:30","version":-2147483648}',
        )
        call(client.spend_limits.retrieve, "id_or_external_id", "id")
        self.assertEqual(
            requests, ["GET /api/v2/customers/id_or_external_id/spend-limits/id"]
        )

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"action":"stop","amount":9007199254740993,"archived":false,"archived_at":"2024-03-15T10:30:45.123+02:00","created_at":"2024-03-15T10:30:45.123+02:00","currency":"sample","id":"spend_limit_id_40","notify_customer":false,"set_by":"customer","status":"reached","threshold_percents":["sample"],"updated_at":"2023-12-31T23:59:59.999-05:30","version":-2147483648}',
        )
        call(
            client.spend_limits.update,
            "id_or_external_id",
            "id",
            body=decode(UpdateSpendLimit, "{}"),
        )
        self.assertEqual(
            requests, ["PATCH /api/v2/customers/id_or_external_id/spend-limits/id"]
        )

    def test_archive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"action":"stop","amount":9007199254740993,"archived":false,"archived_at":"2024-03-15T10:30:45.123+02:00","created_at":"2024-03-15T10:30:45.123+02:00","currency":"sample","id":"spend_limit_id_40","notify_customer":false,"set_by":"customer","status":"reached","threshold_percents":["sample"],"updated_at":"2023-12-31T23:59:59.999-05:30","version":-2147483648}',
        )
        call(client.spend_limits.archive, "id_or_external_id", "id")
        self.assertEqual(
            requests,
            ["POST /api/v2/customers/id_or_external_id/spend-limits/id/archive"],
        )

    def test_unarchive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"action":"stop","amount":9007199254740993,"archived":false,"archived_at":"2024-03-15T10:30:45.123+02:00","created_at":"2024-03-15T10:30:45.123+02:00","currency":"sample","id":"spend_limit_id_40","notify_customer":false,"set_by":"customer","status":"reached","threshold_percents":["sample"],"updated_at":"2023-12-31T23:59:59.999-05:30","version":-2147483648}',
        )
        call(client.spend_limits.unarchive, "id_or_external_id", "id")
        self.assertEqual(
            requests,
            ["POST /api/v2/customers/id_or_external_id/spend-limits/id/unarchive"],
        )
