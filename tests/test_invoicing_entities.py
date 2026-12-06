# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from perseid_mock import call, mock


class InvoicingEntitiesTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"accounting_currency":"sample","address":{},"country":"country_code_2","default":true,"id":"invoicing_entity_id_67","legal_name":"sample","net_terms":-123456789}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.invoicing_entities.list)
        self.assertEqual(requests, ["GET /api/v2/invoicing-entities"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"accounting_currency":"sample","address":{},"country":"country_code_79","default":true,"id":"invoicing_entity_id_47","legal_name":"sample","net_terms":123456789}',
        )
        call(client.invoicing_entities.retrieve, "id")
        self.assertEqual(requests, ["GET /api/v2/invoicing-entities/id"])
