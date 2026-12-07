# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreateCreditUnit, UpdateCreditUnit

from perseid_mock import call, decode, mock


class CreditUnitsTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"archived":false,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","id":"credit_unit_id_90","name":"sample","plural_name":"sample","precision":2147483647,"prices":{"alpha":"-0.000123"},"updated_at":"2023-12-31T23:59:59.999-05:30"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.credit_units.list)
        self.assertEqual(requests, ["GET /api/v2/credit-units"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","id":"credit_unit_id_44","name":"sample","plural_name":"sample","precision":-123456789,"prices":{"alpha":"12345.6789"},"updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(
            client.credit_units.create,
            body=decode(
                CreateCreditUnit,
                '{"code":"sample","name":"sample","plural_name":"sample","precision":123456789}',
            ),
        )
        self.assertEqual(requests, ["POST /api/v2/credit-units"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","id":"credit_unit_id_44","name":"sample","plural_name":"sample","precision":-123456789,"prices":{"alpha":"12345.6789"},"updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.credit_units.retrieve, "id_or_code")
        self.assertEqual(requests, ["GET /api/v2/credit-units/id_or_code"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","id":"credit_unit_id_44","name":"sample","plural_name":"sample","precision":-123456789,"prices":{"alpha":"12345.6789"},"updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(
            client.credit_units.update,
            "id_or_code",
            body=decode(UpdateCreditUnit, "{}"),
        )
        self.assertEqual(requests, ["PATCH /api/v2/credit-units/id_or_code"])

    def test_archive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","id":"credit_unit_id_44","name":"sample","plural_name":"sample","precision":-123456789,"prices":{"alpha":"12345.6789"},"updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.credit_units.archive, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/credit-units/id_or_code/archive"])

    def test_unarchive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","id":"credit_unit_id_44","name":"sample","plural_name":"sample","precision":-123456789,"prices":{"alpha":"12345.6789"},"updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.credit_units.unarchive, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/credit-units/id_or_code/unarchive"])
