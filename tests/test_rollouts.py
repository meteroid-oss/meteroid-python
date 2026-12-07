# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreateRollout, CancelRollout, ScheduleRollout

from perseid_mock import call, decode, mock


class RolloutsTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"counts":{"applied":-9007199254740993,"blocked":-9007199254740993,"changed":-9007199254740993,"failed":-9007199254740993,"left_out":-9007199254740993,"notices_sent":9007199254740993,"preparing":9007199254740993,"ready":9007199254740993,"sales_led":9007199254740993,"self_serve":-9007199254740993,"superseded":9007199254740993,"to_review":-9007199254740993,"total":-9007199254740993,"withdrawn":-9007199254740993,"written":9007199254740993},"created_at":"2023-12-31T23:59:59.999-05:30","currencies":["sample"],"id":"sample","kind":"indexation","name":"sample","retire_source":false,"revision":-2147483648,"settings":{"contract_cap":"contract_uplift","delay_months":-2147483648,"negotiated":"list","notice_days":-2147483648,"notify":false,"ramp":false,"review_days":123456789,"review_default":"accept","sales_led":"automatic"},"source_plan":{"code":"sample","id":"plan_id_2"},"source_versions":[2147483647],"status":"draft","totals":[{"after_monthly_amount":-9007199254740993,"before_monthly_amount":9007199254740993,"currency":"sample","subscriptions":9007199254740993}]}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.rollouts.list)
        self.assertEqual(requests, ["GET /api/v2/rollouts"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"counts":{"applied":-9007199254740993,"blocked":-9007199254740993,"changed":9007199254740993,"failed":9007199254740993,"left_out":-9007199254740993,"notices_sent":9007199254740993,"preparing":9007199254740993,"ready":-9007199254740993,"sales_led":-9007199254740993,"self_serve":-9007199254740993,"superseded":-9007199254740993,"to_review":-9007199254740993,"total":-9007199254740993,"withdrawn":-9007199254740993,"written":-9007199254740993},"created_at":"2024-03-15T10:30:45.123+02:00","currencies":["sample"],"id":"sample","kind":"indexation","name":"sample","retire_source":false,"revision":2147483647,"settings":{"contract_cap":"contract_uplift","delay_months":2147483647,"negotiated":"keep_discount","notice_days":2147483647,"notify":false,"ramp":false,"review_days":2147483647,"review_default":"keep","sales_led":"automatic"},"source_plan":{"code":"sample","id":"plan_id_40"},"source_versions":[-2147483648],"status":"scheduled","totals":[{"after_monthly_amount":-9007199254740993,"before_monthly_amount":9007199254740993,"currency":"sample","subscriptions":9007199254740993}]}',
        )
        call(
            client.rollouts.create,
            body=decode(
                CreateRollout,
                '{"kind":"plan_move","name":"sample","source_plan":"sample"}',
            ),
        )
        self.assertEqual(requests, ["POST /api/v2/rollouts"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"counts":{"applied":-9007199254740993,"blocked":-9007199254740993,"changed":9007199254740993,"failed":9007199254740993,"left_out":-9007199254740993,"notices_sent":9007199254740993,"preparing":9007199254740993,"ready":-9007199254740993,"sales_led":-9007199254740993,"self_serve":-9007199254740993,"superseded":-9007199254740993,"to_review":-9007199254740993,"total":-9007199254740993,"withdrawn":-9007199254740993,"written":-9007199254740993},"created_at":"2024-03-15T10:30:45.123+02:00","currencies":["sample"],"id":"sample","kind":"indexation","name":"sample","retire_source":false,"revision":2147483647,"settings":{"contract_cap":"contract_uplift","delay_months":2147483647,"negotiated":"keep_discount","notice_days":2147483647,"notify":false,"ramp":false,"review_days":2147483647,"review_default":"keep","sales_led":"automatic"},"source_plan":{"code":"sample","id":"plan_id_40"},"source_versions":[-2147483648],"status":"scheduled","totals":[{"after_monthly_amount":-9007199254740993,"before_monthly_amount":9007199254740993,"currency":"sample","subscriptions":9007199254740993}]}',
        )
        call(client.rollouts.retrieve, "id")
        self.assertEqual(requests, ["GET /api/v2/rollouts/id"])

    def test_cancel(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"counts":{"applied":-9007199254740993,"blocked":-9007199254740993,"changed":9007199254740993,"failed":9007199254740993,"left_out":-9007199254740993,"notices_sent":9007199254740993,"preparing":9007199254740993,"ready":-9007199254740993,"sales_led":-9007199254740993,"self_serve":-9007199254740993,"superseded":-9007199254740993,"to_review":-9007199254740993,"total":-9007199254740993,"withdrawn":-9007199254740993,"written":-9007199254740993},"created_at":"2024-03-15T10:30:45.123+02:00","currencies":["sample"],"id":"sample","kind":"indexation","name":"sample","retire_source":false,"revision":2147483647,"settings":{"contract_cap":"contract_uplift","delay_months":2147483647,"negotiated":"keep_discount","notice_days":2147483647,"notify":false,"ramp":false,"review_days":2147483647,"review_default":"keep","sales_led":"automatic"},"source_plan":{"code":"sample","id":"plan_id_40"},"source_versions":[-2147483648],"status":"scheduled","totals":[{"after_monthly_amount":-9007199254740993,"before_monthly_amount":9007199254740993,"currency":"sample","subscriptions":9007199254740993}]}',
        )
        call(client.rollouts.cancel, "id", body=decode(CancelRollout, "{}"))
        self.assertEqual(requests, ["POST /api/v2/rollouts/id/cancel"])

    def test_schedule(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"counts":{"applied":-9007199254740993,"blocked":-9007199254740993,"changed":9007199254740993,"failed":9007199254740993,"left_out":-9007199254740993,"notices_sent":9007199254740993,"preparing":9007199254740993,"ready":-9007199254740993,"sales_led":-9007199254740993,"self_serve":-9007199254740993,"superseded":-9007199254740993,"to_review":-9007199254740993,"total":-9007199254740993,"withdrawn":-9007199254740993,"written":-9007199254740993},"created_at":"2024-03-15T10:30:45.123+02:00","currencies":["sample"],"id":"sample","kind":"indexation","name":"sample","retire_source":false,"revision":2147483647,"settings":{"contract_cap":"contract_uplift","delay_months":2147483647,"negotiated":"keep_discount","notice_days":2147483647,"notify":false,"ramp":false,"review_days":2147483647,"review_default":"keep","sales_led":"automatic"},"source_plan":{"code":"sample","id":"plan_id_40"},"source_versions":[-2147483648],"status":"scheduled","totals":[{"after_monthly_amount":-9007199254740993,"before_monthly_amount":9007199254740993,"currency":"sample","subscriptions":9007199254740993}]}',
        )
        call(
            client.rollouts.schedule,
            "id",
            body=decode(ScheduleRollout, '{"revision":-2147483648}'),
        )
        self.assertEqual(requests, ["POST /api/v2/rollouts/id/schedule"])

    def test_list_subscriptions(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"customer":{"id":"customer_id_20","name":"sample"},"notify":true,"review":"none","segment_reasons":["contract"],"status":"failed","subscription":{"id":"subscription_id_49"}}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.rollouts.list_subscriptions, "id")
        self.assertEqual(requests, ["GET /api/v2/rollouts/id/subscriptions"])

    def test_list_subscription_price_changes(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"currency":"sample","effective_date":"2024-02-29","lines":[{"change":"repriced","name":"sample","usage":true}],"period_months":2147483647,"rollout":"sample"}]}',
        )
        call(client.rollouts.list_subscription_price_changes, "id_or_external_id")
        self.assertEqual(
            requests, ["GET /api/v2/subscriptions/id_or_external_id/price-changes"]
        )
