# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreateRateCard, UpdateRateCard, SetRates

from perseid_mock import call, decode, mock


class RateCardsTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"archived":false,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","denomination":"credit_unit","dimensions":["sample"],"id":"rate_card_id_78","metric":{"code":"sample","id":"billable_metric_id_67"},"name":"sample","on_unmatched":"ignore","unit_size":"-0.000123"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.rate_cards.list)
        self.assertEqual(requests, ["GET /api/v2/rate-cards"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","denomination":"credit_unit","dimensions":["sample"],"id":"rate_card_id_13","metric":{"code":"sample","id":"billable_metric_id_50"},"name":"sample","on_unmatched":"hold","unit_size":"-0.000123","at":"2024-02-29","rates":[{"effective_from":"2024-02-29","key":["sample"]}],"scheduled":[{"effective_from":"2024-02-29","key":["sample"]}]}',
        )
        call(
            client.rate_cards.create,
            body=decode(
                CreateRateCard,
                '{"code":"sample","dimensions":["sample"],"metric":"sample","name":"sample"}',
            ),
        )
        self.assertEqual(requests, ["POST /api/v2/rate-cards"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","denomination":"credit_unit","dimensions":["sample"],"id":"rate_card_id_13","metric":{"code":"sample","id":"billable_metric_id_50"},"name":"sample","on_unmatched":"hold","unit_size":"-0.000123","at":"2024-02-29","rates":[{"effective_from":"2024-02-29","key":["sample"]}],"scheduled":[{"effective_from":"2024-02-29","key":["sample"]}]}',
        )
        call(client.rate_cards.retrieve, "id_or_code")
        self.assertEqual(requests, ["GET /api/v2/rate-cards/id_or_code"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","denomination":"credit_unit","dimensions":["sample"],"id":"rate_card_id_13","metric":{"code":"sample","id":"billable_metric_id_50"},"name":"sample","on_unmatched":"hold","unit_size":"-0.000123","at":"2024-02-29","rates":[{"effective_from":"2024-02-29","key":["sample"]}],"scheduled":[{"effective_from":"2024-02-29","key":["sample"]}]}',
        )
        call(client.rate_cards.update, "id_or_code", body=decode(UpdateRateCard, "{}"))
        self.assertEqual(requests, ["PATCH /api/v2/rate-cards/id_or_code"])

    def test_archive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","denomination":"credit_unit","dimensions":["sample"],"id":"rate_card_id_13","metric":{"code":"sample","id":"billable_metric_id_50"},"name":"sample","on_unmatched":"hold","unit_size":"-0.000123","at":"2024-02-29","rates":[{"effective_from":"2024-02-29","key":["sample"]}],"scheduled":[{"effective_from":"2024-02-29","key":["sample"]}]}',
        )
        call(client.rate_cards.archive, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/rate-cards/id_or_code/archive"])

    def test_list_changes(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"actor":{"type":"user"},"id":"entity_activity_id_2","kind":"created","occurred_at":"2023-12-31T23:59:59.999-05:30"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.rate_cards.list_changes, "id_or_code")
        self.assertEqual(requests, ["GET /api/v2/rate-cards/id_or_code/changes"])

    def test_update_rates(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"inserted":-9007199254740993,"rate_card":{"archived":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","denomination":"money","dimensions":["sample"],"id":"rate_card_id_32","metric":{"code":"sample","id":"billable_metric_id_66"},"name":"sample","on_unmatched":"hold","unit_size":"-0.000123","at":"2024-02-29","rates":[{"effective_from":"2024-02-29","key":["sample"]}],"scheduled":[{"effective_from":"2024-02-29","key":["sample"]}]},"removed":-9007199254740993,"replaced":9007199254740993,"unchanged":-9007199254740993}',
        )
        call(client.rate_cards.update_rates, "id_or_code", body=decode(SetRates, "{}"))
        self.assertEqual(requests, ["PATCH /api/v2/rate-cards/id_or_code/rates"])

    def test_unarchive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","denomination":"credit_unit","dimensions":["sample"],"id":"rate_card_id_13","metric":{"code":"sample","id":"billable_metric_id_50"},"name":"sample","on_unmatched":"hold","unit_size":"-0.000123","at":"2024-02-29","rates":[{"effective_from":"2024-02-29","key":["sample"]}],"scheduled":[{"effective_from":"2024-02-29","key":["sample"]}]}',
        )
        call(client.rate_cards.unarchive, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/rate-cards/id_or_code/unarchive"])
