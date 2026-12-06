# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreateManagedQuantity, UpdateManagedQuantity

from perseid_mock import call, decode, mock


class ManagedQuantitiesTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"archived":false,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","id":"managed_quantity_id_90","name":"sample","on_decrease":"at_period_end","on_increase":"immediately"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.managed_quantities.list)
        self.assertEqual(requests, ["GET /api/v2/managed-quantities"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","id":"managed_quantity_id_44","name":"sample","on_decrease":"at_period_end","on_increase":"next_period"}',
        )
        call(
            client.managed_quantities.create,
            body=decode(CreateManagedQuantity, '{"code":"sample","name":"sample"}'),
        )
        self.assertEqual(requests, ["POST /api/v2/managed-quantities"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","id":"managed_quantity_id_44","name":"sample","on_decrease":"at_period_end","on_increase":"next_period"}',
        )
        call(client.managed_quantities.retrieve, "id_or_code")
        self.assertEqual(requests, ["GET /api/v2/managed-quantities/id_or_code"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","id":"managed_quantity_id_44","name":"sample","on_decrease":"at_period_end","on_increase":"next_period"}',
        )
        call(
            client.managed_quantities.update,
            "id_or_code",
            body=decode(UpdateManagedQuantity, "{}"),
        )
        self.assertEqual(requests, ["PATCH /api/v2/managed-quantities/id_or_code"])

    def test_archive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","id":"managed_quantity_id_44","name":"sample","on_decrease":"at_period_end","on_increase":"next_period"}',
        )
        call(client.managed_quantities.archive, "id_or_code")
        self.assertEqual(
            requests, ["POST /api/v2/managed-quantities/id_or_code/archive"]
        )

    def test_unarchive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"code":"sample","created_at":"2023-12-31T23:59:59.999-05:30","id":"managed_quantity_id_44","name":"sample","on_decrease":"at_period_end","on_increase":"next_period"}',
        )
        call(client.managed_quantities.unarchive, "id_or_code")
        self.assertEqual(
            requests, ["POST /api/v2/managed-quantities/id_or_code/unarchive"]
        )
