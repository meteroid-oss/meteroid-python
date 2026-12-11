# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from perseid_mock import call, mock


class CustomersPaymentMethodsTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"created_at":"2024-03-15T10:30:45.123+02:00","default":true,"id":"customer_payment_method_id_67","label":"sample","type":"card","updated_at":"2023-12-31T23:59:59.999-05:30"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.customers.payment_methods.list, "id_or_external_id")
        self.assertEqual(
            requests, ["GET /api/v2/customers/id_or_external_id/payment-methods"]
        )

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"created_at":"2023-12-31T23:59:59.999-05:30","default":true,"id":"customer_payment_method_id_47","label":"sample","type":"other","updated_at":"2024-03-15T10:30:45.123+02:00"}',
        )
        call(client.customers.payment_methods.retrieve, "id_or_external_id", "id")
        self.assertEqual(
            requests, ["GET /api/v2/customers/id_or_external_id/payment-methods/id"]
        )

    def test_delete(self) -> None:
        client, requests = mock(204, None, "")
        call(client.customers.payment_methods.delete, "id_or_external_id", "id")
        self.assertEqual(
            requests, ["DELETE /api/v2/customers/id_or_external_id/payment-methods/id"]
        )
