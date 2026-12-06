# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import (
    CreateCustomPropertyDefinition,
    UpdateCustomPropertyDefinition,
)

from perseid_mock import call, decode, mock


class CustomPropertyDefinitionsTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"archived":false,"config":{},"created_at":"2024-03-15T10:30:45.123+02:00","display_order":2147483647,"entity_type":"feature","id":"custom_property_definition_id_47","key":"sample","name":"sample","required":false,"type":"date"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.custom_property_definitions.list)
        self.assertEqual(requests, ["GET /api/v2/custom-property-definitions"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"config":{},"created_at":"2024-03-15T10:30:45.123+02:00","display_order":-123456789,"entity_type":"invoice","id":"custom_property_definition_id_99","key":"sample","name":"sample","required":true,"type":"date"}',
        )
        call(
            client.custom_property_definitions.create,
            body=decode(
                CreateCustomPropertyDefinition,
                '{"entity_type":"subscription","key":"sample","name":"sample","type":"email"}',
            ),
        )
        self.assertEqual(requests, ["POST /api/v2/custom-property-definitions"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"config":{},"created_at":"2024-03-15T10:30:45.123+02:00","display_order":-123456789,"entity_type":"invoice","id":"custom_property_definition_id_99","key":"sample","name":"sample","required":true,"type":"date"}',
        )
        call(client.custom_property_definitions.retrieve, "id")
        self.assertEqual(requests, ["GET /api/v2/custom-property-definitions/id"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"config":{},"created_at":"2024-03-15T10:30:45.123+02:00","display_order":-123456789,"entity_type":"invoice","id":"custom_property_definition_id_99","key":"sample","name":"sample","required":true,"type":"date"}',
        )
        call(
            client.custom_property_definitions.update,
            "id",
            body=decode(UpdateCustomPropertyDefinition, "{}"),
        )
        self.assertEqual(requests, ["PATCH /api/v2/custom-property-definitions/id"])

    def test_archive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"config":{},"created_at":"2024-03-15T10:30:45.123+02:00","display_order":-123456789,"entity_type":"invoice","id":"custom_property_definition_id_99","key":"sample","name":"sample","required":true,"type":"date"}',
        )
        call(client.custom_property_definitions.archive, "id")
        self.assertEqual(
            requests, ["POST /api/v2/custom-property-definitions/id/archive"]
        )

    def test_unarchive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":false,"config":{},"created_at":"2024-03-15T10:30:45.123+02:00","display_order":-123456789,"entity_type":"invoice","id":"custom_property_definition_id_99","key":"sample","name":"sample","required":true,"type":"date"}',
        )
        call(client.custom_property_definitions.unarchive, "id")
        self.assertEqual(
            requests, ["POST /api/v2/custom-property-definitions/id/unarchive"]
        )
