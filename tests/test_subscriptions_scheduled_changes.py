# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from perseid_mock import call, mock


class SubscriptionsScheduledChangesTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"effective_date":"1999-12-31","id":"scheduled_event_id_2","initiated_by_customer":true,"type":"amendment"}]}',
        )
        call(client.subscriptions.scheduled_changes.list, "id_or_external_id")
        self.assertEqual(
            requests, ["GET /api/v2/subscriptions/id_or_external_id/scheduled-changes"]
        )

    def test_revoke(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"activation":"on_checkout","billing_day_anchor":123456789,"cadence":"annual","created_at":"2024-03-15T10:30:45.123+02:00","currency":"sample","currency_provisional":true,"current_period":{"start":"2024-02-29"},"custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_5","name":"sample"},"dates":{"start_date":"2024-02-29"},"grants":[{"type":"discount","add_ons":[{"code":"sample","id":"add_on_id_99"}],"applied_at":"2024-03-15T10:30:45.123+02:00","applied_coupon":"applied_coupon_id_20","dates":{"end_date":"1999-12-31","start_date":"2024-02-29"},"discount":{"type":"percentage","percent":"-0.000123"},"id":"offer_grant_id_1","source":{"coupon":{"code":"sample","id":"coupon_id_63"},"offer":{"code":"sample","id":"offer_id_79","name":"sample"},"type":"quote"},"status":"withdrawn","window":{"duration":{"type":"forever"},"from":"billing_start"}}],"id":"subscription_id_83","invoicing":{"auto_finalize":true,"charge_automatically":true,"net_terms":-123456789},"mrr":{"amount":-9007199254740993,"currency":"sample"},"plan":{"code":"sample","id":"plan_id_71"},"status":"completed","tax_inclusive":true,"updated_at":"2023-12-31T23:59:59.999-05:30","add_ons":[{"add_on":{"code":"sample","id":"add_on_id_52"},"name":"sample","quantity":-2147483648}],"charges":[{"product":"sample","origin":"plan"}],"coupons":[{"coupon":{"code":"sample","id":"coupon_id_12"},"redeemed_at":"2024-03-15T10:30:45.123+02:00","status":"withdrawn"}],"entitlement_overrides":[{"created_at":"2023-12-31T23:59:59.999-05:30","effect":"set","feature":"sample","id":"entitlement_id_49","level":"customer","owner":{"id":"sample","type":"feature"},"updated_at":"2024-03-15T10:30:45.123+02:00","value":{"type":"on"}}],"levels":{"alpha":"12345.6789"},"metrics_not_attributed":["sample"],"quantities":{"alpha":{"held":"12345.6789","pending":[{"effective_at":"2024-03-15T10:30:45.123+02:00","value":"-0.000123"}]}},"schedule":[{"effective_date":"2024-02-29","id":"scheduled_event_id_21","initiated_by_customer":true,"type":"phase"}],"warnings":["sample"]}',
        )
        call(client.subscriptions.scheduled_changes.revoke, "id_or_external_id", "id")
        self.assertEqual(
            requests,
            ["DELETE /api/v2/subscriptions/id_or_external_id/scheduled-changes/id"],
        )
