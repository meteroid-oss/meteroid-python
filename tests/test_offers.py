# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreateOffer, UpdateOffer

from perseid_mock import call, decode, mock


class OffersTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"archived":false,"archived_at":"2023-12-31T23:59:59.999-05:30","catalog":true,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","description":"sample","eligibility":{"once_per":"plan"},"grants":[{"type":"discount","add_ons":[{"code":"sample","id":"add_on_id_11"}],"discount":{"type":"percentage","percent":"12345.6789"},"id":"offer_grant_id_95","window":{"duration":{"type":"forever"},"from":"start"}}],"id":"offer_id_47","name":"sample","trial":{"at_end":{"type":"convert"},"days":-2147483648,"entitlements_from":{"code":"sample","id":"plan_id_20"},"missing_payment_method":{"type":"await_payment"},"payment_method":"optional"},"updated_at":"2023-12-31T23:59:59.999-05:30","used_by":{"coupons":[{"code":"sample","id":"coupon_id_90"}],"plans":[{"code":"sample","id":"plan_id_33"}],"subscriptions":9007199254740993}}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.offers.list)
        self.assertEqual(requests, ["GET /api/v2/offers"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"archived_at":"2024-03-15T10:30:45.123+02:00","catalog":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","description":"sample","eligibility":{"once_per":"product_family"},"grants":[{"type":"discount","add_ons":[{"code":"sample","id":"add_on_id_62"}],"discount":{"type":"percentage","percent":"12345.6789"},"id":"offer_grant_id_57","window":{"duration":{"type":"forever"},"from":"billing_start"}}],"id":"offer_id_99","name":"sample","trial":{"at_end":{"type":"convert"},"days":123456789,"entitlements_from":{"code":"sample","id":"plan_id_68"},"missing_payment_method":{"type":"await_payment"},"payment_method":"required"},"updated_at":"2024-03-15T10:30:45.123+02:00","used_by":{"coupons":[{"code":"sample","id":"coupon_id_33"}],"plans":[{"code":"sample","id":"plan_id_5"}],"subscriptions":-9007199254740993}}',
        )
        call(client.offers.create, body=decode(CreateOffer, '{"name":"sample"}'))
        self.assertEqual(requests, ["POST /api/v2/offers"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"archived_at":"2024-03-15T10:30:45.123+02:00","catalog":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","description":"sample","eligibility":{"once_per":"product_family"},"grants":[{"type":"discount","add_ons":[{"code":"sample","id":"add_on_id_62"}],"discount":{"type":"percentage","percent":"12345.6789"},"id":"offer_grant_id_57","window":{"duration":{"type":"forever"},"from":"billing_start"}}],"id":"offer_id_99","name":"sample","trial":{"at_end":{"type":"convert"},"days":123456789,"entitlements_from":{"code":"sample","id":"plan_id_68"},"missing_payment_method":{"type":"await_payment"},"payment_method":"required"},"updated_at":"2024-03-15T10:30:45.123+02:00","used_by":{"coupons":[{"code":"sample","id":"coupon_id_33"}],"plans":[{"code":"sample","id":"plan_id_5"}],"subscriptions":-9007199254740993}}',
        )
        call(client.offers.retrieve, "id_or_code")
        self.assertEqual(requests, ["GET /api/v2/offers/id_or_code"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"archived_at":"2024-03-15T10:30:45.123+02:00","catalog":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","description":"sample","eligibility":{"once_per":"product_family"},"grants":[{"type":"discount","add_ons":[{"code":"sample","id":"add_on_id_62"}],"discount":{"type":"percentage","percent":"12345.6789"},"id":"offer_grant_id_57","window":{"duration":{"type":"forever"},"from":"billing_start"}}],"id":"offer_id_99","name":"sample","trial":{"at_end":{"type":"convert"},"days":123456789,"entitlements_from":{"code":"sample","id":"plan_id_68"},"missing_payment_method":{"type":"await_payment"},"payment_method":"required"},"updated_at":"2024-03-15T10:30:45.123+02:00","used_by":{"coupons":[{"code":"sample","id":"coupon_id_33"}],"plans":[{"code":"sample","id":"plan_id_5"}],"subscriptions":-9007199254740993}}',
        )
        call(client.offers.update, "id_or_code", body=decode(UpdateOffer, "{}"))
        self.assertEqual(requests, ["PATCH /api/v2/offers/id_or_code"])

    def test_archive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"archived_at":"2024-03-15T10:30:45.123+02:00","catalog":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","description":"sample","eligibility":{"once_per":"product_family"},"grants":[{"type":"discount","add_ons":[{"code":"sample","id":"add_on_id_62"}],"discount":{"type":"percentage","percent":"12345.6789"},"id":"offer_grant_id_57","window":{"duration":{"type":"forever"},"from":"billing_start"}}],"id":"offer_id_99","name":"sample","trial":{"at_end":{"type":"convert"},"days":123456789,"entitlements_from":{"code":"sample","id":"plan_id_68"},"missing_payment_method":{"type":"await_payment"},"payment_method":"required"},"updated_at":"2024-03-15T10:30:45.123+02:00","used_by":{"coupons":[{"code":"sample","id":"coupon_id_33"}],"plans":[{"code":"sample","id":"plan_id_5"}],"subscriptions":-9007199254740993}}',
        )
        call(client.offers.archive, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/offers/id_or_code/archive"])

    def test_unarchive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"archived_at":"2024-03-15T10:30:45.123+02:00","catalog":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","description":"sample","eligibility":{"once_per":"product_family"},"grants":[{"type":"discount","add_ons":[{"code":"sample","id":"add_on_id_62"}],"discount":{"type":"percentage","percent":"12345.6789"},"id":"offer_grant_id_57","window":{"duration":{"type":"forever"},"from":"billing_start"}}],"id":"offer_id_99","name":"sample","trial":{"at_end":{"type":"convert"},"days":123456789,"entitlements_from":{"code":"sample","id":"plan_id_68"},"missing_payment_method":{"type":"await_payment"},"payment_method":"required"},"updated_at":"2024-03-15T10:30:45.123+02:00","used_by":{"coupons":[{"code":"sample","id":"coupon_id_33"}],"plans":[{"code":"sample","id":"plan_id_5"}],"subscriptions":-9007199254740993}}',
        )
        call(client.offers.unarchive, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/offers/id_or_code/unarchive"])
