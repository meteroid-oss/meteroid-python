# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from perseid_mock import call, mock


class ChecksTest(unittest.TestCase):
    def test_check_entitlement(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"allowed":false,"as_of":"2024-03-15T10:30:45.123+02:00","attributes_ignored":["sample"],"exact":true,"feature":{"code":"sample","id":"feature_id_29"},"has_access":true,"in_overage":true,"lag_ms":-9007199254740993,"levels":[{"allowed":false,"in_overage":false,"near_limit":true,"path":"sample"}],"limits":[{"behavior":"SOFT","has_access":true,"limit":"12345.6789","remaining":"12345.6789","usage_limit_id":"usage_limit_id_1","used":"-0.000123"}],"near_limit":false,"reason":"USAGE_UNAVAILABLE","usage_source":"read","warnings":["sample"]}',
        )
        call(client.checks.check_entitlement, "id_or_alias", "feature_id_or_code")
        self.assertEqual(
            requests,
            ["GET /api/v1/customers/id_or_alias/entitlements/feature_id_or_code/check"],
        )
