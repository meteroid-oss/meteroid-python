# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import UpdateCreditNote

from perseid_mock import call, decode, mock


class CreditNotesTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"created_at":"2023-12-31T23:59:59.999-05:30","credited":-9007199254740993,"currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_40","name":"sample"},"customer_details":{"id":"customer_id_92","name":"sample"},"debt_cancelled":9007199254740993,"files":{"pdf":false,"xml":true},"id":"credit_note_id_39","invoice":{"id":"invoice_id_37","number":"sample"},"number":"sample","origin":"plan_change","refunded":-9007199254740993,"status":"finalized","subtotal":-9007199254740993,"tax":-9007199254740993,"taxes":[{"amount":-9007199254740993,"name":"sample","rate":"-0.000123","taxable_amount":9007199254740993}],"total":-9007199254740993,"type":"debt_cancellation"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.credit_notes.list)
        self.assertEqual(requests, ["GET /api/v2/credit-notes"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"created_at":"2023-12-31T23:59:59.999-05:30","credited":9007199254740993,"currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_29","name":"sample"},"customer_details":{"id":"customer_id_2","name":"sample"},"debt_cancelled":-9007199254740993,"files":{"pdf":false,"xml":false},"id":"credit_note_id_1","invoice":{"id":"invoice_id_23","number":"sample"},"number":"sample","origin":"cancellation","refunded":9007199254740993,"status":"finalized","subtotal":-9007199254740993,"tax":9007199254740993,"taxes":[{"amount":9007199254740993,"name":"sample","rate":"12345.6789","taxable_amount":9007199254740993}],"total":-9007199254740993,"type":"debt_cancellation"}',
        )
        call(client.credit_notes.retrieve, "id")
        self.assertEqual(requests, ["GET /api/v2/credit-notes/id"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"created_at":"2023-12-31T23:59:59.999-05:30","credited":9007199254740993,"currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_29","name":"sample"},"customer_details":{"id":"customer_id_2","name":"sample"},"debt_cancelled":-9007199254740993,"files":{"pdf":false,"xml":false},"id":"credit_note_id_1","invoice":{"id":"invoice_id_23","number":"sample"},"number":"sample","origin":"cancellation","refunded":9007199254740993,"status":"finalized","subtotal":-9007199254740993,"tax":9007199254740993,"taxes":[{"amount":9007199254740993,"name":"sample","rate":"12345.6789","taxable_amount":9007199254740993}],"total":-9007199254740993,"type":"debt_cancellation"}',
        )
        call(client.credit_notes.update, "id", body=decode(UpdateCreditNote, "{}"))
        self.assertEqual(requests, ["PATCH /api/v2/credit-notes/id"])

    def test_finalize(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"created_at":"2023-12-31T23:59:59.999-05:30","credited":9007199254740993,"currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_29","name":"sample"},"customer_details":{"id":"customer_id_2","name":"sample"},"debt_cancelled":-9007199254740993,"files":{"pdf":false,"xml":false},"id":"credit_note_id_1","invoice":{"id":"invoice_id_23","number":"sample"},"number":"sample","origin":"cancellation","refunded":9007199254740993,"status":"finalized","subtotal":-9007199254740993,"tax":9007199254740993,"taxes":[{"amount":9007199254740993,"name":"sample","rate":"12345.6789","taxable_amount":9007199254740993}],"total":-9007199254740993,"type":"debt_cancellation"}',
        )
        call(client.credit_notes.finalize, "id")
        self.assertEqual(requests, ["POST /api/v2/credit-notes/id/finalize"])

    def test_download_pdf(self) -> None:
        client, requests = mock(200, "application/octet-stream", "sample")
        with call(client.credit_notes.download_pdf, "id") as response:
            self.assertEqual(response.read(), b"sample")
        self.assertEqual(requests, ["GET /api/v2/credit-notes/id/pdf"])

    def test_void(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"created_at":"2023-12-31T23:59:59.999-05:30","credited":9007199254740993,"currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_29","name":"sample"},"customer_details":{"id":"customer_id_2","name":"sample"},"debt_cancelled":-9007199254740993,"files":{"pdf":false,"xml":false},"id":"credit_note_id_1","invoice":{"id":"invoice_id_23","number":"sample"},"number":"sample","origin":"cancellation","refunded":9007199254740993,"status":"finalized","subtotal":-9007199254740993,"tax":9007199254740993,"taxes":[{"amount":9007199254740993,"name":"sample","rate":"12345.6789","taxable_amount":9007199254740993}],"total":-9007199254740993,"type":"debt_cancellation"}',
        )
        call(client.credit_notes.void, "id")
        self.assertEqual(requests, ["POST /api/v2/credit-notes/id/void"])

    def test_download_xml(self) -> None:
        client, requests = mock(200, "application/octet-stream", "sample")
        with call(client.credit_notes.download_xml, "id") as response:
            self.assertEqual(response.read(), b"sample")
        self.assertEqual(requests, ["GET /api/v2/credit-notes/id/xml"])
