# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import (
    CreateFeatureRequest,
    AcceptFeatureRequest,
    DeclineFeatureRequest,
)

from perseid_mock import call, decode, mock


class FeatureRequestsTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"created_at":"2023-12-31T23:59:59.999-05:30","customer":{"id":"customer_id_20","name":"sample"},"id":"sample","items":[{"type":"feature","feature":{"code":"sample","id":"feature_id_56"},"id":"sample"}],"message":"sample","source":"client","status":"declined"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.feature_requests.list)
        self.assertEqual(requests, ["GET /api/v2/feature-requests"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"created_at":"2023-12-31T23:59:59.999-05:30","customer":{"id":"customer_id_5","name":"sample"},"id":"sample","items":[{"type":"feature","feature":{"code":"sample","id":"feature_id_25"},"id":"sample"}],"message":"sample","source":"api","status":"open"}',
        )
        call(
            client.feature_requests.create,
            body=decode(
                CreateFeatureRequest,
                '{"customer":"sample","items":[{"type":"feature","feature":"sample"}]}',
            ),
        )
        self.assertEqual(requests, ["POST /api/v2/feature-requests"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"created_at":"2023-12-31T23:59:59.999-05:30","customer":{"id":"customer_id_5","name":"sample"},"id":"sample","items":[{"type":"feature","feature":{"code":"sample","id":"feature_id_25"},"id":"sample"}],"message":"sample","source":"api","status":"open"}',
        )
        call(client.feature_requests.retrieve, "id")
        self.assertEqual(requests, ["GET /api/v2/feature-requests/id"])

    def test_accept(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"created_at":"2023-12-31T23:59:59.999-05:30","customer":{"id":"customer_id_5","name":"sample"},"id":"sample","items":[{"type":"feature","feature":{"code":"sample","id":"feature_id_25"},"id":"sample"}],"message":"sample","source":"api","status":"open"}',
        )
        call(
            client.feature_requests.accept,
            "id",
            body=decode(AcceptFeatureRequest, "{}"),
        )
        self.assertEqual(requests, ["POST /api/v2/feature-requests/id/accept"])

    def test_decline(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"created_at":"2023-12-31T23:59:59.999-05:30","customer":{"id":"customer_id_5","name":"sample"},"id":"sample","items":[{"type":"feature","feature":{"code":"sample","id":"feature_id_25"},"id":"sample"}],"message":"sample","source":"api","status":"open"}',
        )
        call(
            client.feature_requests.decline,
            "id",
            body=decode(DeclineFeatureRequest, "{}"),
        )
        self.assertEqual(requests, ["POST /api/v2/feature-requests/id/decline"])
