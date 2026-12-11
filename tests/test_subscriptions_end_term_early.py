# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import EndTermEarlyInput

from perseid_mock import call, decode, mock


class SubscriptionsEndTermEarlyTest(unittest.TestCase):
    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"credit_notes":[{"id":"credit_note_id_56","number":"sample"}],"effective_date":"2024-02-29","invoices":[{"id":"invoice_id_78","number":"sample"}],"status":"scheduled"}',
        )
        call(
            client.subscriptions.end_term_early.create,
            "id_or_external_id",
            body=decode(EndTermEarlyInput, '{"reason":"sample"}'),
        )
        self.assertEqual(
            requests, ["POST /api/v2/subscriptions/id_or_external_id/end-term-early"]
        )

    def test_preview(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"direction":"downgrade","documents":[{"currency":"sample","lines":[{"amount":9007199254740993,"end_date":"1999-12-31","id":"sample","kind":"credit","name":"sample","prorated":true,"start_date":"2024-02-29","tax":9007199254740993,"tax_rate":"12345.6789","taxable_amount":9007199254740993,"total":9007199254740993}],"total":9007199254740993,"type":"invoice"}],"effective_date":"2024-02-29","incomplete":false,"subscription_after":{"activation":"on_start","billing_day_anchor":2147483647,"cadence":"monthly","created_at":"2024-03-15T10:30:45.123+02:00","currency":"sample","currency_provisional":false,"current_period":{"start":"1999-12-31"},"custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"customer":{"id":"customer_id_27","name":"sample"},"dates":{"start_date":"2024-02-29"},"grants":[{"type":"discount","add_ons":[{"code":"sample","id":"add_on_id_93"}],"applied_at":"2024-03-15T10:30:45.123+02:00","applied_coupon":"applied_coupon_id_43","dates":{"end_date":"2024-02-29","start_date":"1999-12-31"},"discount":{"type":"percentage","percent":"-0.000123"},"id":"offer_grant_id_22","source":{"coupon":{"code":"sample","id":"coupon_id_4"},"offer":{"code":"sample","id":"offer_id_19","name":"sample"},"type":"retention"},"status":"withdrawn","window":{"duration":{"type":"forever"},"from":"billing_start"}}],"id":"subscription_id_68","invoicing":{"auto_finalize":false,"charge_automatically":true,"net_terms":-123456789},"mrr":{"amount":-9007199254740993,"currency":"sample"},"plan":{"code":"sample","id":"plan_id_40"},"status":"active","tax_inclusive":false,"updated_at":"2024-03-15T10:30:45.123+02:00","add_ons":[{"add_on":{"code":"sample","id":"add_on_id_52"},"name":"sample","quantity":123456789}],"charges":[{"product":"sample","origin":"amendment"}],"coupons":[{"coupon":{"code":"sample","id":"coupon_id_76"},"redeemed_at":"2024-03-15T10:30:45.123+02:00","status":"withdrawn"}],"entitlement_overrides":[{"created_at":"2023-12-31T23:59:59.999-05:30","effect":"add","feature":"sample","id":"entitlement_id_80","level":"customer","owner":{"id":"sample","type":"quote"},"updated_at":"2024-03-15T10:30:45.123+02:00","value":{"type":"on"}}],"levels":{"alpha":"12345.6789"},"metrics_not_attributed":["sample"],"quantities":{"alpha":{"held":"12345.6789","pending":[{"effective_at":"2024-03-15T10:30:45.123+02:00","value":"12345.6789"}]}},"schedule":[{"effective_date":"1999-12-31","id":"scheduled_event_id_70","initiated_by_customer":false,"type":"plan_change"}],"warnings":["sample"]},"when":"date"}',
        )
        call(
            client.subscriptions.end_term_early.preview,
            "id_or_external_id",
            body=decode(EndTermEarlyInput, '{"reason":"sample"}'),
        )
        self.assertEqual(
            requests,
            ["POST /api/v2/subscriptions/id_or_external_id/end-term-early/preview"],
        )
