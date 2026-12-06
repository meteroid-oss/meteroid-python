# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import EstimateUsage

from perseid_mock import call, decode, mock


class UsageTest(unittest.TestCase):
    def test_retrieve_unattributed(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"from":"2023-12-31T23:59:59.999-05:30","metrics":[{"from":"2023-12-31T23:59:59.999-05:30","metric":{"code":"sample","id":"billable_metric_id_88"},"name":"sample","quantity":"12345.6789","subscriptions":[{"id":"subscription_id_91"}],"to":"2024-03-15T10:30:45.123+02:00"}],"to":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.usage.retrieve_unattributed, "id_or_external_id")
        self.assertEqual(
            requests, ["GET /api/v2/customers/id_or_external_id/usage/unattributed"]
        )

    def test_retrieve_for_subscription(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"from":"2024-03-15T10:30:45.123+02:00","metrics":[{"groups":[{"dimensions":{"alpha":"sample"},"quantity":"-0.000123"}],"metric":{"code":"sample","id":"billable_metric_id_97"},"name":"sample","quantity":"-0.000123"}],"to":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.usage.retrieve_for_subscription, "id_or_external_id")
        self.assertEqual(
            requests, ["GET /api/v2/subscriptions/id_or_external_id/usage"]
        )

    def test_estimate(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"complete":false,"computed_at":"2024-03-15T10:30:45.123+02:00","metrics":[{"metric":{"code":"sample","id":"billable_metric_id_95"},"name":"sample"}],"timestamp":"2024-03-15T10:30:45.123+02:00","totals":[{"amount_decimal":"12345.6789"}]}',
        )
        call(
            client.usage.estimate,
            "id_or_external_id",
            body=decode(EstimateUsage, '{"code":"sample"}'),
        )
        self.assertEqual(
            requests, ["POST /api/v2/subscriptions/id_or_external_id/usage/estimate"]
        )
