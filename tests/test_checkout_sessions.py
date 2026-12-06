# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreateCheckoutSession

from perseid_mock import call, decode, mock


class CheckoutSessionsTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"add_ons":[{"add_on":{"code":"sample","id":"add_on_id_61"},"quantity":-123456789}],"coupons":[{"code":"sample","id":"coupon_id_60"}],"created_at":"2024-03-15T10:30:45.123+02:00","customer":{"id":"customer_id_67","name":"sample"},"id":"checkout_session_id_39","invoicing":{"auto_finalize":false,"charge_automatically":false},"plan":{"code":"sample","id":"plan_id_69"},"status":"awaiting_payment","type":"subscription_activation"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.checkout_sessions.list)
        self.assertEqual(requests, ["GET /api/v2/checkout-sessions"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"add_ons":[{"add_on":{"code":"sample","id":"add_on_id_53"},"quantity":-2147483648}],"coupons":[{"code":"sample","id":"coupon_id_24"}],"created_at":"2023-12-31T23:59:59.999-05:30","customer":{"id":"customer_id_50","name":"sample"},"id":"checkout_session_id_1","invoicing":{"auto_finalize":false,"charge_automatically":true},"plan":{"code":"sample","id":"plan_id_32"},"status":"completed","type":"plan_change"}',
        )
        call(
            client.checkout_sessions.create,
            body=decode(CreateCheckoutSession, '{"customer":"sample","plan":"sample"}'),
        )
        self.assertEqual(requests, ["POST /api/v2/checkout-sessions"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"add_ons":[{"add_on":{"code":"sample","id":"add_on_id_53"},"quantity":-2147483648}],"coupons":[{"code":"sample","id":"coupon_id_24"}],"created_at":"2023-12-31T23:59:59.999-05:30","customer":{"id":"customer_id_50","name":"sample"},"id":"checkout_session_id_1","invoicing":{"auto_finalize":false,"charge_automatically":true},"plan":{"code":"sample","id":"plan_id_32"},"status":"completed","type":"plan_change"}',
        )
        call(client.checkout_sessions.retrieve, "id")
        self.assertEqual(requests, ["GET /api/v2/checkout-sessions/id"])

    def test_cancel(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"add_ons":[{"add_on":{"code":"sample","id":"add_on_id_53"},"quantity":-2147483648}],"coupons":[{"code":"sample","id":"coupon_id_24"}],"created_at":"2023-12-31T23:59:59.999-05:30","customer":{"id":"customer_id_50","name":"sample"},"id":"checkout_session_id_1","invoicing":{"auto_finalize":false,"charge_automatically":true},"plan":{"code":"sample","id":"plan_id_32"},"status":"completed","type":"plan_change"}',
        )
        call(client.checkout_sessions.cancel, "id")
        self.assertEqual(requests, ["POST /api/v2/checkout-sessions/id/cancel"])

    def test_complete(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"add_ons":[{"add_on":{"code":"sample","id":"add_on_id_53"},"quantity":-2147483648}],"coupons":[{"code":"sample","id":"coupon_id_24"}],"created_at":"2023-12-31T23:59:59.999-05:30","customer":{"id":"customer_id_50","name":"sample"},"id":"checkout_session_id_1","invoicing":{"auto_finalize":false,"charge_automatically":true},"plan":{"code":"sample","id":"plan_id_32"},"status":"completed","type":"plan_change"}',
        )
        call(client.checkout_sessions.complete, "id")
        self.assertEqual(requests, ["POST /api/v2/checkout-sessions/id/complete"])
