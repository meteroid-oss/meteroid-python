# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreateMetric, UpdateMetric, PreviewAttribution

from perseid_mock import call, decode, mock


class MetricsTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"aggregation":"mean","archived":true,"attributed_to":{"type":"customer"},"code":"sample","counts_money":true,"created_at":"2023-12-31T23:59:59.999-05:30","event_code":"sample","family":{"code":"sample","id":"product_family_id_83"},"filters":[{"op":"not_equal","property":"sample","values":["sample"]}],"id":"billable_metric_id_67","name":"sample"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.metrics.list)
        self.assertEqual(requests, ["GET /api/v2/metrics"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"aggregation":"max","archived":false,"attributed_to":{"type":"customer"},"code":"sample","counts_money":false,"created_at":"2024-03-15T10:30:45.123+02:00","event_code":"sample","family":{"code":"sample","id":"product_family_id_8"},"filters":[{"op":"not_in","property":"sample","values":["sample"]}],"id":"billable_metric_id_31","name":"sample"}',
        )
        call(
            client.metrics.create,
            body=decode(CreateMetric, '{"aggregation":"max","name":"sample"}'),
        )
        self.assertEqual(requests, ["POST /api/v2/metrics"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"aggregation":"max","archived":false,"attributed_to":{"type":"customer"},"code":"sample","counts_money":false,"created_at":"2024-03-15T10:30:45.123+02:00","event_code":"sample","family":{"code":"sample","id":"product_family_id_8"},"filters":[{"op":"not_in","property":"sample","values":["sample"]}],"id":"billable_metric_id_31","name":"sample"}',
        )
        call(client.metrics.retrieve, "id_or_code")
        self.assertEqual(requests, ["GET /api/v2/metrics/id_or_code"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"aggregation":"max","archived":false,"attributed_to":{"type":"customer"},"code":"sample","counts_money":false,"created_at":"2024-03-15T10:30:45.123+02:00","event_code":"sample","family":{"code":"sample","id":"product_family_id_8"},"filters":[{"op":"not_in","property":"sample","values":["sample"]}],"id":"billable_metric_id_31","name":"sample"}',
        )
        call(client.metrics.update, "id_or_code", body=decode(UpdateMetric, "{}"))
        self.assertEqual(requests, ["PATCH /api/v2/metrics/id_or_code"])

    def test_archive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"aggregation":"max","archived":false,"attributed_to":{"type":"customer"},"code":"sample","counts_money":false,"created_at":"2024-03-15T10:30:45.123+02:00","event_code":"sample","family":{"code":"sample","id":"product_family_id_8"},"filters":[{"op":"not_in","property":"sample","values":["sample"]}],"id":"billable_metric_id_31","name":"sample"}',
        )
        call(client.metrics.archive, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/metrics/id_or_code/archive"])

    def test_preview_attribution(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"additive":false,"customer_subscriptions":"12345.6789","draft_invoices":-2147483648,"from":"2024-03-15T10:30:45.123+02:00","not_billed":"-0.000123","resource_subscriptions":"12345.6789","sampled":false,"sampled_customers":123456789,"until":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(
            client.metrics.preview_attribution,
            "id_or_code",
            body=decode(PreviewAttribution, '{"attributed_to":{"type":"customer"}}'),
        )
        self.assertEqual(
            requests, ["POST /api/v2/metrics/id_or_code/attribution/preview"]
        )

    def test_unarchive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"aggregation":"max","archived":false,"attributed_to":{"type":"customer"},"code":"sample","counts_money":false,"created_at":"2024-03-15T10:30:45.123+02:00","event_code":"sample","family":{"code":"sample","id":"product_family_id_8"},"filters":[{"op":"not_in","property":"sample","values":["sample"]}],"id":"billable_metric_id_31","name":"sample"}',
        )
        call(client.metrics.unarchive, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/metrics/id_or_code/unarchive"])
