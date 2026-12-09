# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import UpdateInvoice, MarkPaid

from perseid_mock import call, decode, mock


class InvoicesTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"amount_due":-9007199254740993,"amount_paid":-9007199254740993,"applied_credits":9007199254740993,"auto_collection":true,"carried_balance":-9007199254740993,"coupons":[{"amount":-9007199254740993,"name":"sample"}],"created_at":"2023-12-31T23:59:59.999-05:30","currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_8","name":"sample"},"customer_details":{"id":"customer_id_83","name":"sample"},"discount":9007199254740993,"files":{"pdf":false,"xml":false},"id":"invoice_id_67","invoice_date":"1999-12-31","net_terms":2147483647,"payment_status":"paid","period_start":"2024-02-29","promotional_credits":9007199254740993,"status":"uncollectible","subtotal":9007199254740993,"tax":-9007199254740993,"tax_inclusive":true,"taxes":[{"amount":9007199254740993,"name":"sample","rate":"-0.000123","taxable_amount":9007199254740993}],"total":-9007199254740993,"type":"one_off","updated_at":"2024-03-15T10:30:45.123+02:00"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.invoices.list)
        self.assertEqual(requests, ["GET /api/v2/invoices"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"amount_due":-9007199254740993,"amount_paid":9007199254740993,"applied_credits":-9007199254740993,"auto_collection":true,"carried_balance":-9007199254740993,"coupons":[{"amount":-9007199254740993,"name":"sample"}],"created_at":"2024-03-15T10:30:45.123+02:00","currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_88","name":"sample"},"customer_details":{"id":"customer_id_31","name":"sample"},"discount":-9007199254740993,"files":{"pdf":true,"xml":true},"id":"invoice_id_81","invoice_date":"2024-02-29","net_terms":123456789,"payment_status":"carried","period_start":"1999-12-31","promotional_credits":-9007199254740993,"status":"finalized","subtotal":9007199254740993,"tax":9007199254740993,"tax_inclusive":true,"taxes":[{"amount":9007199254740993,"name":"sample","rate":"12345.6789","taxable_amount":9007199254740993}],"total":9007199254740993,"type":"final","updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.invoices.retrieve, "id")
        self.assertEqual(requests, ["GET /api/v2/invoices/id"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"amount_due":-9007199254740993,"amount_paid":9007199254740993,"applied_credits":-9007199254740993,"auto_collection":true,"carried_balance":-9007199254740993,"coupons":[{"amount":-9007199254740993,"name":"sample"}],"created_at":"2024-03-15T10:30:45.123+02:00","currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_88","name":"sample"},"customer_details":{"id":"customer_id_31","name":"sample"},"discount":-9007199254740993,"files":{"pdf":true,"xml":true},"id":"invoice_id_81","invoice_date":"2024-02-29","net_terms":123456789,"payment_status":"carried","period_start":"1999-12-31","promotional_credits":-9007199254740993,"status":"finalized","subtotal":9007199254740993,"tax":9007199254740993,"tax_inclusive":true,"taxes":[{"amount":9007199254740993,"name":"sample","rate":"12345.6789","taxable_amount":9007199254740993}],"total":9007199254740993,"type":"final","updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.invoices.update, "id", body=decode(UpdateInvoice, "{}"))
        self.assertEqual(requests, ["PATCH /api/v2/invoices/id"])

    def test_finalize(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"amount_due":-9007199254740993,"amount_paid":9007199254740993,"applied_credits":-9007199254740993,"auto_collection":true,"carried_balance":-9007199254740993,"coupons":[{"amount":-9007199254740993,"name":"sample"}],"created_at":"2024-03-15T10:30:45.123+02:00","currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_88","name":"sample"},"customer_details":{"id":"customer_id_31","name":"sample"},"discount":-9007199254740993,"files":{"pdf":true,"xml":true},"id":"invoice_id_81","invoice_date":"2024-02-29","net_terms":123456789,"payment_status":"carried","period_start":"1999-12-31","promotional_credits":-9007199254740993,"status":"finalized","subtotal":9007199254740993,"tax":9007199254740993,"tax_inclusive":true,"taxes":[{"amount":9007199254740993,"name":"sample","rate":"12345.6789","taxable_amount":9007199254740993}],"total":9007199254740993,"type":"final","updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.invoices.finalize, "id")
        self.assertEqual(requests, ["POST /api/v2/invoices/id/finalize"])

    def test_mark_paid(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"amount_due":-9007199254740993,"amount_paid":9007199254740993,"applied_credits":-9007199254740993,"auto_collection":true,"carried_balance":-9007199254740993,"coupons":[{"amount":-9007199254740993,"name":"sample"}],"created_at":"2024-03-15T10:30:45.123+02:00","currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_88","name":"sample"},"customer_details":{"id":"customer_id_31","name":"sample"},"discount":-9007199254740993,"files":{"pdf":true,"xml":true},"id":"invoice_id_81","invoice_date":"2024-02-29","net_terms":123456789,"payment_status":"carried","period_start":"1999-12-31","promotional_credits":-9007199254740993,"status":"finalized","subtotal":9007199254740993,"tax":9007199254740993,"tax_inclusive":true,"taxes":[{"amount":9007199254740993,"name":"sample","rate":"12345.6789","taxable_amount":9007199254740993}],"total":9007199254740993,"type":"final","updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.invoices.mark_paid, "id", body=decode(MarkPaid, "{}"))
        self.assertEqual(requests, ["POST /api/v2/invoices/id/mark-paid"])

    def test_mark_uncollectible(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"amount_due":-9007199254740993,"amount_paid":9007199254740993,"applied_credits":-9007199254740993,"auto_collection":true,"carried_balance":-9007199254740993,"coupons":[{"amount":-9007199254740993,"name":"sample"}],"created_at":"2024-03-15T10:30:45.123+02:00","currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_88","name":"sample"},"customer_details":{"id":"customer_id_31","name":"sample"},"discount":-9007199254740993,"files":{"pdf":true,"xml":true},"id":"invoice_id_81","invoice_date":"2024-02-29","net_terms":123456789,"payment_status":"carried","period_start":"1999-12-31","promotional_credits":-9007199254740993,"status":"finalized","subtotal":9007199254740993,"tax":9007199254740993,"tax_inclusive":true,"taxes":[{"amount":9007199254740993,"name":"sample","rate":"12345.6789","taxable_amount":9007199254740993}],"total":9007199254740993,"type":"final","updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.invoices.mark_uncollectible, "id")
        self.assertEqual(requests, ["POST /api/v2/invoices/id/mark-uncollectible"])

    def test_create_payment_link(self) -> None:
        client, requests = mock(200, "application/json", '{"url":"sample"}')
        call(client.invoices.create_payment_link, "id")
        self.assertEqual(requests, ["POST /api/v2/invoices/id/payment-link"])

    def test_download_pdf(self) -> None:
        client, requests = mock(200, "application/octet-stream", "sample")
        with call(client.invoices.download_pdf, "id") as response:
            self.assertEqual(response.read(), b"sample")
        self.assertEqual(requests, ["GET /api/v2/invoices/id/pdf"])

    def test_refresh(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"amount_due":-9007199254740993,"amount_paid":9007199254740993,"applied_credits":-9007199254740993,"auto_collection":true,"carried_balance":-9007199254740993,"coupons":[{"amount":-9007199254740993,"name":"sample"}],"created_at":"2024-03-15T10:30:45.123+02:00","currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_88","name":"sample"},"customer_details":{"id":"customer_id_31","name":"sample"},"discount":-9007199254740993,"files":{"pdf":true,"xml":true},"id":"invoice_id_81","invoice_date":"2024-02-29","net_terms":123456789,"payment_status":"carried","period_start":"1999-12-31","promotional_credits":-9007199254740993,"status":"finalized","subtotal":9007199254740993,"tax":9007199254740993,"tax_inclusive":true,"taxes":[{"amount":9007199254740993,"name":"sample","rate":"12345.6789","taxable_amount":9007199254740993}],"total":9007199254740993,"type":"final","updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.invoices.refresh, "id")
        self.assertEqual(requests, ["POST /api/v2/invoices/id/refresh"])

    def test_void(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"amount_due":-9007199254740993,"amount_paid":9007199254740993,"applied_credits":-9007199254740993,"auto_collection":true,"carried_balance":-9007199254740993,"coupons":[{"amount":-9007199254740993,"name":"sample"}],"created_at":"2024-03-15T10:30:45.123+02:00","currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_88","name":"sample"},"customer_details":{"id":"customer_id_31","name":"sample"},"discount":-9007199254740993,"files":{"pdf":true,"xml":true},"id":"invoice_id_81","invoice_date":"2024-02-29","net_terms":123456789,"payment_status":"carried","period_start":"1999-12-31","promotional_credits":-9007199254740993,"status":"finalized","subtotal":9007199254740993,"tax":9007199254740993,"tax_inclusive":true,"taxes":[{"amount":9007199254740993,"name":"sample","rate":"12345.6789","taxable_amount":9007199254740993}],"total":9007199254740993,"type":"final","updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.invoices.void, "id")
        self.assertEqual(requests, ["POST /api/v2/invoices/id/void"])

    def test_download_xml(self) -> None:
        client, requests = mock(200, "application/octet-stream", "sample")
        with call(client.invoices.download_xml, "id") as response:
            self.assertEqual(response.read(), b"sample")
        self.assertEqual(requests, ["GET /api/v2/invoices/id/xml"])
