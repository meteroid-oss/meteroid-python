# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import (
    CustomerCreateRequest,
    CustomerUpdateRequest,
    CustomerPatchRequest,
    CustomerPortalTokenRequest,
)

from perseid_mock import call, decode, mock


class CustomersTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"currency":"BHD","custom_properties":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}},"custom_taxes":[{"name":"sample","rate":"sample","tax_code":"sample"}],"id":"customer_id_27","invoicing_emails":["sample"],"invoicing_entity_id":"invoicing_entity_id_67","name":"sample","preferred_locales":["sample"]}],"pagination_meta":{"page":-123456789,"per_page":-123456789,"total_items":-9007199254740993,"total_pages":123456789}}',
        )
        call(client.customers.list)
        self.assertEqual(requests, ["GET /api/v1/customers"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"currency":"ERN","custom_properties":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}},"custom_taxes":[{"name":"sample","rate":"sample","tax_code":"sample"}],"id":"customer_id_26","invoicing_emails":["sample"],"invoicing_entity_id":"invoicing_entity_id_31","name":"sample","preferred_locales":["sample"]}',
        )
        call(client.customers.create, body=decode(CustomerCreateRequest, "{}"))
        self.assertEqual(requests, ["POST /api/v1/customers"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"currency":"ERN","custom_properties":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}},"custom_taxes":[{"name":"sample","rate":"sample","tax_code":"sample"}],"id":"customer_id_26","invoicing_emails":["sample"],"invoicing_entity_id":"invoicing_entity_id_31","name":"sample","preferred_locales":["sample"]}',
        )
        call(client.customers.retrieve, "id_or_alias")
        self.assertEqual(requests, ["GET /api/v1/customers/id_or_alias"])

    def test_replace(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"currency":"ERN","custom_properties":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}},"custom_taxes":[{"name":"sample","rate":"sample","tax_code":"sample"}],"id":"customer_id_26","invoicing_emails":["sample"],"invoicing_entity_id":"invoicing_entity_id_31","name":"sample","preferred_locales":["sample"]}',
        )
        call(
            client.customers.replace,
            "id_or_alias",
            body=decode(
                CustomerUpdateRequest,
                '{"custom_taxes":[{"name":"sample","rate":"sample","tax_code":"sample"}],"invoicing_emails":["sample"],"invoicing_entity_id":"invoicing_entity_id_83"}',
            ),
        )
        self.assertEqual(requests, ["PUT /api/v1/customers/id_or_alias"])

    def test_archive(self) -> None:
        client, requests = mock(204, None, "")
        call(client.customers.archive, "id_or_alias")
        self.assertEqual(requests, ["DELETE /api/v1/customers/id_or_alias"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"currency":"ERN","custom_properties":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}},"custom_taxes":[{"name":"sample","rate":"sample","tax_code":"sample"}],"id":"customer_id_26","invoicing_emails":["sample"],"invoicing_entity_id":"invoicing_entity_id_31","name":"sample","preferred_locales":["sample"]}',
        )
        call(
            client.customers.update,
            "id_or_alias",
            body=decode(CustomerPatchRequest, "{}"),
        )
        self.assertEqual(requests, ["PATCH /api/v1/customers/id_or_alias"])

    def test_list_entitlements(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"attributes_ignored":["sample"],"data":[{"feature":{"code":"sample","id":"feature_id_41","name":"sample"},"levels":[{"path":"sample","policy":{"at_limit":"DENY","resets":"BILLING_CYCLE"}}],"scope":"resource","value":{"type":"BOOLEAN","enabled":true}}],"etag":"sample","warnings":["sample"]}',
        )
        call(client.customers.list_entitlements, "id_or_alias")
        self.assertEqual(requests, ["GET /api/v1/customers/id_or_alias/entitlements"])

    def test_create_portal_token(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"api_url":"sample","expires_at":"2024-03-15T10:30:45.123+02:00","portal_link":"sample","portal_url":"sample","token":"sample"}',
        )
        call(
            client.customers.create_portal_token,
            "id_or_alias",
            body=decode(CustomerPortalTokenRequest, "{}"),
        )
        self.assertEqual(requests, ["POST /api/v1/customers/id_or_alias/portal-token"])

    def test_unarchive(self) -> None:
        client, requests = mock(204, None, "")
        call(client.customers.unarchive, "id_or_alias")
        self.assertEqual(requests, ["POST /api/v1/customers/id_or_alias/unarchive"])
