# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import PlanDraft, PlanPhasesInput, QuoteTerm

from perseid_mock import call, decode, mock


class PlansDraftTest(unittest.TestCase):
    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","family":{"code":"sample","id":"product_family_id_24"},"has_draft":false,"id":"plan_id_40","listing":{"hide_price":true,"popular":true,"sales_led":false,"unlisted":true},"name":"sample","status":"archived","type":"standard"}',
        )
        call(client.plans.draft.update, "id_or_code", body=decode(PlanDraft, "{}"))
        self.assertEqual(requests, ["PUT /api/v2/plans/id_or_code/draft"])

    def test_delete(self) -> None:
        client, requests = mock(204, None, "")
        call(client.plans.draft.delete, "id_or_code")
        self.assertEqual(requests, ["DELETE /api/v2/plans/id_or_code/draft"])

    def test_update_phases(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","family":{"code":"sample","id":"product_family_id_24"},"has_draft":false,"id":"plan_id_40","listing":{"hide_price":true,"popular":true,"sales_led":false,"unlisted":true},"name":"sample","status":"archived","type":"standard"}',
        )
        call(
            client.plans.draft.update_phases,
            "id_or_code",
            body=decode(PlanPhasesInput, '{"phases":[{"offset_months":123456789}]}'),
        )
        self.assertEqual(requests, ["PUT /api/v2/plans/id_or_code/draft/phases"])

    def test_publish(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","family":{"code":"sample","id":"product_family_id_24"},"has_draft":false,"id":"plan_id_40","listing":{"hide_price":true,"popular":true,"sales_led":false,"unlisted":true},"name":"sample","status":"archived","type":"standard"}',
        )
        call(client.plans.draft.publish, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/plans/id_or_code/draft/publish"])

    def test_update_term(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","family":{"code":"sample","id":"product_family_id_24"},"has_draft":false,"id":"plan_id_40","listing":{"hide_price":true,"popular":true,"sales_led":false,"unlisted":true},"name":"sample","status":"archived","type":"standard"}',
        )
        call(
            client.plans.draft.update_term,
            "id_or_code",
            body=decode(QuoteTerm, '{"term_months":-2147483648}'),
        )
        self.assertEqual(requests, ["PUT /api/v2/plans/id_or_code/draft/term"])

    def test_delete_term(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","family":{"code":"sample","id":"product_family_id_24"},"has_draft":false,"id":"plan_id_40","listing":{"hide_price":true,"popular":true,"sales_led":false,"unlisted":true},"name":"sample","status":"archived","type":"standard"}',
        )
        call(client.plans.draft.delete_term, "id_or_code")
        self.assertEqual(requests, ["DELETE /api/v2/plans/id_or_code/draft/term"])
