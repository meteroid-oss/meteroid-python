# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreatePlan, UpdatePlan

from perseid_mock import call, decode, mock


class PlansTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"archived":false,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","family":{"code":"sample","id":"product_family_id_60"},"has_draft":true,"id":"plan_id_25","listing":{"hide_price":true,"popular":false,"sales_led":false,"unlisted":true},"name":"sample","status":"archived","type":"standard"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.plans.list)
        self.assertEqual(requests, ["GET /api/v2/plans"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","family":{"code":"sample","id":"product_family_id_24"},"has_draft":false,"id":"plan_id_40","listing":{"hide_price":true,"popular":true,"sales_led":false,"unlisted":true},"name":"sample","status":"archived","type":"standard"}',
        )
        call(
            client.plans.create, body=decode(CreatePlan, '{"draft":{},"name":"sample"}')
        )
        self.assertEqual(requests, ["POST /api/v2/plans"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","family":{"code":"sample","id":"product_family_id_24"},"has_draft":false,"id":"plan_id_40","listing":{"hide_price":true,"popular":true,"sales_led":false,"unlisted":true},"name":"sample","status":"archived","type":"standard"}',
        )
        call(client.plans.retrieve, "id_or_code")
        self.assertEqual(requests, ["GET /api/v2/plans/id_or_code"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","family":{"code":"sample","id":"product_family_id_24"},"has_draft":false,"id":"plan_id_40","listing":{"hide_price":true,"popular":true,"sales_led":false,"unlisted":true},"name":"sample","status":"archived","type":"standard"}',
        )
        call(client.plans.update, "id_or_code", body=decode(UpdatePlan, "{}"))
        self.assertEqual(requests, ["PATCH /api/v2/plans/id_or_code"])

    def test_archive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","family":{"code":"sample","id":"product_family_id_24"},"has_draft":false,"id":"plan_id_40","listing":{"hide_price":true,"popular":true,"sales_led":false,"unlisted":true},"name":"sample","status":"archived","type":"standard"}',
        )
        call(client.plans.archive, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/plans/id_or_code/archive"])

    def test_unarchive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","family":{"code":"sample","id":"product_family_id_24"},"has_draft":false,"id":"plan_id_40","listing":{"hide_price":true,"popular":true,"sales_led":false,"unlisted":true},"name":"sample","status":"archived","type":"standard"}',
        )
        call(client.plans.unarchive, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/plans/id_or_code/unarchive"])

    def test_list_versions(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"created_at":"2023-12-31T23:59:59.999-05:30","currency":"sample","number":2147483647,"status":"draft"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.plans.list_versions, "id_or_code")
        self.assertEqual(requests, ["GET /api/v2/plans/id_or_code/versions"])
