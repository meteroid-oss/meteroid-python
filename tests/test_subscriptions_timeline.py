# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import TimelineEdit

from perseid_mock import call, decode, mock


class SubscriptionsTimelineTest(unittest.TestCase):
    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"add_ons":[{"add_on":"add_on_id_9","at_end":{"type":"remove"},"end_date":"2024-02-29","free":true,"id":"timeline_item_id_67","label":"sample","prorated":true,"reason":"sample","start_date":"1999-12-31","subscription_add_on":"subscription_add_on_id_67"}],"discounts":[{"charge":"subscription_price_component_id_93","end_date":"1999-12-31","id":"timeline_item_id_37","label":"sample","name":"sample","percent":"12345.6789","prorated":true,"reason":"sample","start_date":"2024-02-29"}],"phases":[{"add_ons":[{"add_on":"sample"}],"charges":[{}],"end_date":"2024-02-29","id":"subscription_phase_id_81","label":"sample","min_seats":[{"managed_quantity":"sample","seats":"12345.6789"}],"minimum":{"type":"kept"},"promotions":[{"type":"discount","add_ons":[{"code":"sample","id":"add_on_id_95"}],"discount":{"type":"percentage","percent":"12345.6789"}}],"prorated":false,"sequence":-2147483648,"start_date":"1999-12-31"}],"projection":{"end_date":"1999-12-31","invoices":[{"date":"1999-12-31","lines":[{"amount":9007199254740993,"end_date":"1999-12-31","name":"sample","start_date":"2024-02-29"}],"total":-9007199254740993}],"total":9007199254740993},"term":{"auto_renew":true,"cancellation":{"type":"anytime"},"notice_cutoff":"1999-12-31","notice_days":123456789,"renewal_months":-123456789,"term_end":"2024-02-29","uplift_percent":"12345.6789"}}',
        )
        call(client.subscriptions.timeline.retrieve, "id_or_external_id")
        self.assertEqual(
            requests, ["GET /api/v2/subscriptions/id_or_external_id/timeline"]
        )

    def test_edit(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"add_ons":[{"add_on":"add_on_id_9","at_end":{"type":"remove"},"end_date":"2024-02-29","free":true,"id":"timeline_item_id_67","label":"sample","prorated":true,"reason":"sample","start_date":"1999-12-31","subscription_add_on":"subscription_add_on_id_67"}],"discounts":[{"charge":"subscription_price_component_id_93","end_date":"1999-12-31","id":"timeline_item_id_37","label":"sample","name":"sample","percent":"12345.6789","prorated":true,"reason":"sample","start_date":"2024-02-29"}],"phases":[{"add_ons":[{"add_on":"sample"}],"charges":[{}],"end_date":"2024-02-29","id":"subscription_phase_id_81","label":"sample","min_seats":[{"managed_quantity":"sample","seats":"12345.6789"}],"minimum":{"type":"kept"},"promotions":[{"type":"discount","add_ons":[{"code":"sample","id":"add_on_id_95"}],"discount":{"type":"percentage","percent":"12345.6789"}}],"prorated":false,"sequence":-2147483648,"start_date":"1999-12-31"}],"projection":{"end_date":"1999-12-31","invoices":[{"date":"1999-12-31","lines":[{"amount":9007199254740993,"end_date":"1999-12-31","name":"sample","start_date":"2024-02-29"}],"total":-9007199254740993}],"total":9007199254740993},"term":{"auto_renew":true,"cancellation":{"type":"anytime"},"notice_cutoff":"1999-12-31","notice_days":123456789,"renewal_months":-123456789,"term_end":"2024-02-29","uplift_percent":"12345.6789"}}',
        )
        call(
            client.subscriptions.timeline.edit,
            "id_or_external_id",
            body=decode(
                TimelineEdit,
                '{"ops":[{"type":"set_phases","phases":[{"start_date":"1999-12-31"}]}]}',
            ),
        )
        self.assertEqual(
            requests, ["POST /api/v2/subscriptions/id_or_external_id/timeline"]
        )

    def test_preview(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"projection":{"end_date":"1999-12-31","invoices":[{"date":"1999-12-31","lines":[{"amount":9007199254740993,"end_date":"2024-02-29","name":"sample","start_date":"2024-02-29"}],"total":9007199254740993}],"total":9007199254740993}}',
        )
        call(
            client.subscriptions.timeline.preview,
            "id_or_external_id",
            body=decode(
                TimelineEdit,
                '{"ops":[{"type":"set_phases","phases":[{"start_date":"1999-12-31"}]}]}',
            ),
        )
        self.assertEqual(
            requests, ["POST /api/v2/subscriptions/id_or_external_id/timeline/preview"]
        )
