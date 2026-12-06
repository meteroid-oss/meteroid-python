# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import (
    CreateQuote,
    AcceptQuote,
    CancelQuote,
    DuplicateQuote,
    SendQuote,
)

from perseid_mock import call, decode, mock


class QuotesTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"activation":"manual","approval":"approved","create_subscription_on_acceptance":false,"created_at":"2023-12-31T23:59:59.999-05:30","currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_8","name":"sample"},"customer_actions":{},"id":"quote_id_3","invoicing":{"auto_finalize":false,"charge_automatically":false,"net_terms":2147483647},"number":"sample","plan":{"code":"sample","id":"plan_id_67"},"sections":[{"body":"sample","title":"sample"}],"signers":{},"status":"pending","updated_at":"2023-12-31T23:59:59.999-05:30"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.quotes.list)
        self.assertEqual(requests, ["GET /api/v2/quotes"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"activation":"on_start","approval":"not_required","create_subscription_on_acceptance":true,"created_at":"2023-12-31T23:59:59.999-05:30","currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_88","name":"sample"},"customer_actions":{},"id":"quote_id_79","invoicing":{"auto_finalize":true,"charge_automatically":true,"net_terms":2147483647},"number":"sample","plan":{"code":"sample","id":"plan_id_57"},"sections":[{"body":"sample","title":"sample"}],"signers":{},"status":"cancelled","updated_at":"2024-03-15T10:30:45.123+02:00"}',
        )
        call(
            client.quotes.create,
            body=decode(CreateQuote, '{"customer":"sample","plan":"sample"}'),
        )
        self.assertEqual(requests, ["POST /api/v2/quotes"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"activation":"on_start","approval":"not_required","create_subscription_on_acceptance":true,"created_at":"2023-12-31T23:59:59.999-05:30","currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_88","name":"sample"},"customer_actions":{},"id":"quote_id_79","invoicing":{"auto_finalize":true,"charge_automatically":true,"net_terms":2147483647},"number":"sample","plan":{"code":"sample","id":"plan_id_57"},"sections":[{"body":"sample","title":"sample"}],"signers":{},"status":"cancelled","updated_at":"2024-03-15T10:30:45.123+02:00"}',
        )
        call(client.quotes.retrieve, "id")
        self.assertEqual(requests, ["GET /api/v2/quotes/id"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"activation":"on_start","approval":"not_required","create_subscription_on_acceptance":true,"created_at":"2023-12-31T23:59:59.999-05:30","currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_88","name":"sample"},"customer_actions":{},"id":"quote_id_79","invoicing":{"auto_finalize":true,"charge_automatically":true,"net_terms":2147483647},"number":"sample","plan":{"code":"sample","id":"plan_id_57"},"sections":[{"body":"sample","title":"sample"}],"signers":{},"status":"cancelled","updated_at":"2024-03-15T10:30:45.123+02:00"}',
        )
        call(
            client.quotes.update,
            "id",
            body=decode(CreateQuote, '{"customer":"sample","plan":"sample"}'),
        )
        self.assertEqual(requests, ["PUT /api/v2/quotes/id"])

    def test_accept(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"activation":"on_start","approval":"not_required","create_subscription_on_acceptance":true,"created_at":"2023-12-31T23:59:59.999-05:30","currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_88","name":"sample"},"customer_actions":{},"id":"quote_id_79","invoicing":{"auto_finalize":true,"charge_automatically":true,"net_terms":2147483647},"number":"sample","plan":{"code":"sample","id":"plan_id_57"},"sections":[{"body":"sample","title":"sample"}],"signers":{},"status":"cancelled","updated_at":"2024-03-15T10:30:45.123+02:00"}',
        )
        call(
            client.quotes.accept,
            "id",
            body=decode(AcceptQuote, '{"email":"alice@example.com","name":"sample"}'),
        )
        self.assertEqual(requests, ["POST /api/v2/quotes/id/accept"])

    def test_cancel(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"activation":"on_start","approval":"not_required","create_subscription_on_acceptance":true,"created_at":"2023-12-31T23:59:59.999-05:30","currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_88","name":"sample"},"customer_actions":{},"id":"quote_id_79","invoicing":{"auto_finalize":true,"charge_automatically":true,"net_terms":2147483647},"number":"sample","plan":{"code":"sample","id":"plan_id_57"},"sections":[{"body":"sample","title":"sample"}],"signers":{},"status":"cancelled","updated_at":"2024-03-15T10:30:45.123+02:00"}',
        )
        call(client.quotes.cancel, "id", body=decode(CancelQuote, "{}"))
        self.assertEqual(requests, ["POST /api/v2/quotes/id/cancel"])

    def test_convert(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"activation":"on_start","approval":"not_required","create_subscription_on_acceptance":true,"created_at":"2023-12-31T23:59:59.999-05:30","currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_88","name":"sample"},"customer_actions":{},"id":"quote_id_79","invoicing":{"auto_finalize":true,"charge_automatically":true,"net_terms":2147483647},"number":"sample","plan":{"code":"sample","id":"plan_id_57"},"sections":[{"body":"sample","title":"sample"}],"signers":{},"status":"cancelled","updated_at":"2024-03-15T10:30:45.123+02:00"}',
        )
        call(client.quotes.convert, "id")
        self.assertEqual(requests, ["POST /api/v2/quotes/id/convert"])

    def test_duplicate(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"activation":"on_start","approval":"not_required","create_subscription_on_acceptance":true,"created_at":"2023-12-31T23:59:59.999-05:30","currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_88","name":"sample"},"customer_actions":{},"id":"quote_id_79","invoicing":{"auto_finalize":true,"charge_automatically":true,"net_terms":2147483647},"number":"sample","plan":{"code":"sample","id":"plan_id_57"},"sections":[{"body":"sample","title":"sample"}],"signers":{},"status":"cancelled","updated_at":"2024-03-15T10:30:45.123+02:00"}',
        )
        call(client.quotes.duplicate, "id", body=decode(DuplicateQuote, "{}"))
        self.assertEqual(requests, ["POST /api/v2/quotes/id/duplicate"])

    def test_send(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"quote":{"activation":"manual","approval":"approved","create_subscription_on_acceptance":false,"created_at":"2023-12-31T23:59:59.999-05:30","currency":"sample","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_8","name":"sample"},"customer_actions":{},"id":"quote_id_3","invoicing":{"auto_finalize":false,"charge_automatically":false,"net_terms":2147483647},"number":"sample","plan":{"code":"sample","id":"plan_id_67"},"sections":[{"body":"sample","title":"sample"}],"signers":{},"status":"pending","updated_at":"2023-12-31T23:59:59.999-05:30"},"signing_links":[{"email":"alice@example.com","name":"sample","role":"countersigner","url":"sample"}]}',
        )
        call(client.quotes.send, "id", body=decode(SendQuote, "{}"))
        self.assertEqual(requests, ["POST /api/v2/quotes/id/send"])
