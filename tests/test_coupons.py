# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreateCoupon, UpdateCoupon, CheckCoupon

from perseid_mock import call, decode, mock


class CouponsTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"applies_to":{},"archived":false,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","disabled":true,"discount":{"type":"percentage","percent":"-0.000123"},"duration":{"type":"forever"},"id":"coupon_id_39","offer":{"code":"sample","id":"offer_id_82","name":"sample"},"redemption_count":-2147483648,"reusable":true,"updated_at":"2024-03-15T10:30:45.123+02:00"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.coupons.list)
        self.assertEqual(requests, ["GET /api/v2/coupons"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"applies_to":{},"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","disabled":true,"discount":{"type":"percentage","percent":"12345.6789"},"duration":{"type":"forever"},"id":"coupon_id_1","offer":{"code":"sample","id":"offer_id_38","name":"sample"},"redemption_count":-2147483648,"reusable":false,"updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.coupons.create, body=decode(CreateCoupon, '{"code":"sample"}'))
        self.assertEqual(requests, ["POST /api/v2/coupons"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"applies_to":{},"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","disabled":true,"discount":{"type":"percentage","percent":"12345.6789"},"duration":{"type":"forever"},"id":"coupon_id_1","offer":{"code":"sample","id":"offer_id_38","name":"sample"},"redemption_count":-2147483648,"reusable":false,"updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.coupons.retrieve, "id_or_code")
        self.assertEqual(requests, ["GET /api/v2/coupons/id_or_code"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"applies_to":{},"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","disabled":true,"discount":{"type":"percentage","percent":"12345.6789"},"duration":{"type":"forever"},"id":"coupon_id_1","offer":{"code":"sample","id":"offer_id_38","name":"sample"},"redemption_count":-2147483648,"reusable":false,"updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.coupons.update, "id_or_code", body=decode(UpdateCoupon, "{}"))
        self.assertEqual(requests, ["PATCH /api/v2/coupons/id_or_code"])

    def test_archive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"applies_to":{},"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","disabled":true,"discount":{"type":"percentage","percent":"12345.6789"},"duration":{"type":"forever"},"id":"coupon_id_1","offer":{"code":"sample","id":"offer_id_38","name":"sample"},"redemption_count":-2147483648,"reusable":false,"updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.coupons.archive, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/coupons/id_or_code/archive"])

    def test_check(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"coupon":{"code":"sample","id":"coupon_id_39"},"offer":{"code":"sample","id":"offer_id_5","name":"sample"},"refusal":{"code":"already_applied","message":"sample","reason":"expired"},"valid":true}',
        )
        call(client.coupons.check, "id_or_code", body=decode(CheckCoupon, "{}"))
        self.assertEqual(requests, ["POST /api/v2/coupons/id_or_code/check"])

    def test_disable(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"applies_to":{},"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","disabled":true,"discount":{"type":"percentage","percent":"12345.6789"},"duration":{"type":"forever"},"id":"coupon_id_1","offer":{"code":"sample","id":"offer_id_38","name":"sample"},"redemption_count":-2147483648,"reusable":false,"updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.coupons.disable, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/coupons/id_or_code/disable"])

    def test_enable(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"applies_to":{},"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","disabled":true,"discount":{"type":"percentage","percent":"12345.6789"},"duration":{"type":"forever"},"id":"coupon_id_1","offer":{"code":"sample","id":"offer_id_38","name":"sample"},"redemption_count":-2147483648,"reusable":false,"updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.coupons.enable, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/coupons/id_or_code/enable"])

    def test_unarchive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"applies_to":{},"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","disabled":true,"discount":{"type":"percentage","percent":"12345.6789"},"duration":{"type":"forever"},"id":"coupon_id_1","offer":{"code":"sample","id":"offer_id_38","name":"sample"},"redemption_count":-2147483648,"reusable":false,"updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.coupons.unarchive, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/coupons/id_or_code/unarchive"])
