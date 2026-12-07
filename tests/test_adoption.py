# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import ReportMilestone

from perseid_mock import call, decode, mock


class AdoptionTest(unittest.TestCase):
    def test_list_accounts(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"created_at":"sample","customer":"customer_id_67","days_stuck":123456789,"motion":"sample","mrr":{"amount":9007199254740993,"currency":"sample"},"name":"sample","status":"sample","unpaid":{"amount":-9007199254740993,"currency":"sample"}}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.adoption.list_accounts)
        self.assertEqual(requests, ["GET /api/v2/adoption/accounts"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"activated_step":"sample","definition_version":123456789,"milestones":[{"applicable":false,"code":"sample","kind":"sample","name":"sample","outside_definition":true,"required":true}]}',
        )
        call(client.adoption.retrieve, "id_or_external_id")
        self.assertEqual(requests, ["GET /api/v2/customers/id_or_external_id/adoption"])

    def test_report_milestone(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"code":"sample","created":true,"reached_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(
            client.adoption.report_milestone,
            "id_or_external_id",
            body=decode(ReportMilestone, '{"code":"sample"}'),
        )
        self.assertEqual(
            requests, ["POST /api/v2/customers/id_or_external_id/milestones"]
        )

    def test_delete_milestone(self) -> None:
        client, requests = mock(204, None, "")
        call(client.adoption.delete_milestone, "id_or_external_id", "code")
        self.assertEqual(
            requests, ["DELETE /api/v2/customers/id_or_external_id/milestones/code"]
        )
