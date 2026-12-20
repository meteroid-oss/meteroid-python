# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import (
    CreateCustomer,
    UpdateCustomer,
    PaymentMethodSetupInput,
    CreatePortalToken,
)

from perseid_mock import call, decode, mock


class CustomersTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"archived":false,"created_at":"2023-12-31T23:59:59.999-05:30","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"id":"customer_id_39","invoicing":{"emails":["sample"],"entity":"invoicing_entity_id_40","preferred_locales":["sample"]},"name":"sample","tax":{"custom_rates":[{"name":"sample","rate":"-0.000123","tax_code":"sample"}],"status":"reverse_charge"},"type":"individual","updated_at":"2023-12-31T23:59:59.999-05:30"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.customers.list)
        self.assertEqual(requests, ["GET /api/v2/customers"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"created_at":"2023-12-31T23:59:59.999-05:30","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"id":"customer_id_1","invoicing":{"emails":["sample"],"entity":"invoicing_entity_id_44","preferred_locales":["sample"]},"name":"sample","tax":{"custom_rates":[{"name":"sample","rate":"12345.6789","tax_code":"sample"}],"status":"exempt"},"type":"company","updated_at":"2024-03-15T10:30:45.123+02:00"}',
        )
        call(client.customers.create, body=decode(CreateCustomer, "{}"))
        self.assertEqual(requests, ["POST /api/v2/customers"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"created_at":"2023-12-31T23:59:59.999-05:30","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"id":"customer_id_1","invoicing":{"emails":["sample"],"entity":"invoicing_entity_id_44","preferred_locales":["sample"]},"name":"sample","tax":{"custom_rates":[{"name":"sample","rate":"12345.6789","tax_code":"sample"}],"status":"exempt"},"type":"company","updated_at":"2024-03-15T10:30:45.123+02:00"}',
        )
        call(client.customers.retrieve, "id_or_external_id")
        self.assertEqual(requests, ["GET /api/v2/customers/id_or_external_id"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"created_at":"2023-12-31T23:59:59.999-05:30","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"id":"customer_id_1","invoicing":{"emails":["sample"],"entity":"invoicing_entity_id_44","preferred_locales":["sample"]},"name":"sample","tax":{"custom_rates":[{"name":"sample","rate":"12345.6789","tax_code":"sample"}],"status":"exempt"},"type":"company","updated_at":"2024-03-15T10:30:45.123+02:00"}',
        )
        call(
            client.customers.update,
            "id_or_external_id",
            body=decode(UpdateCustomer, "{}"),
        )
        self.assertEqual(requests, ["PATCH /api/v2/customers/id_or_external_id"])

    def test_archive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"created_at":"2023-12-31T23:59:59.999-05:30","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"id":"customer_id_1","invoicing":{"emails":["sample"],"entity":"invoicing_entity_id_44","preferred_locales":["sample"]},"name":"sample","tax":{"custom_rates":[{"name":"sample","rate":"12345.6789","tax_code":"sample"}],"status":"exempt"},"type":"company","updated_at":"2024-03-15T10:30:45.123+02:00"}',
        )
        call(client.customers.archive, "id_or_external_id")
        self.assertEqual(requests, ["POST /api/v2/customers/id_or_external_id/archive"])

    def test_list_payment_method_options(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"available":false,"type":"direct_debit"}]}',
        )
        call(client.customers.list_payment_method_options, "id_or_external_id")
        self.assertEqual(
            requests, ["GET /api/v2/customers/id_or_external_id/payment-method-options"]
        )

    def test_create_payment_method_setup(self) -> None:
        client, requests = mock(
            200, "application/json", '{"type":"direct_debit","url":"sample"}'
        )
        call(
            client.customers.create_payment_method_setup,
            "id_or_external_id",
            body=decode(
                PaymentMethodSetupInput, '{"return_url":"sample","type":"card"}'
            ),
        )
        self.assertEqual(
            requests, ["POST /api/v2/customers/id_or_external_id/payment-method-setups"]
        )

    def test_create_portal_token(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"api_url":"sample","expires_at":"2024-03-15T10:30:45.123+02:00","token":"sample","url":"sample"}',
        )
        call(
            client.customers.create_portal_token,
            "id_or_external_id",
            body=decode(CreatePortalToken, "{}"),
        )
        self.assertEqual(
            requests, ["POST /api/v2/customers/id_or_external_id/portal-token"]
        )

    def test_unarchive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"created_at":"2023-12-31T23:59:59.999-05:30","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"id":"customer_id_1","invoicing":{"emails":["sample"],"entity":"invoicing_entity_id_44","preferred_locales":["sample"]},"name":"sample","tax":{"custom_rates":[{"name":"sample","rate":"12345.6789","tax_code":"sample"}],"status":"exempt"},"type":"company","updated_at":"2024-03-15T10:30:45.123+02:00"}',
        )
        call(client.customers.unarchive, "id_or_external_id")
        self.assertEqual(
            requests, ["POST /api/v2/customers/id_or_external_id/unarchive"]
        )
