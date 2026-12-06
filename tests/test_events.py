# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import IngestEvents, AmendEvent, VoidEvent

from perseid_mock import call, decode, mock


class EventsTest(unittest.TestCase):
    def test_ingest(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"accepted":-9007199254740993,"rejected":[{"event_id":"sample","index":-9007199254740993,"message":"sample","path":"sample"}]}',
        )
        call(
            client.events.ingest,
            body=decode(
                IngestEvents,
                '{"events":[{"code":"sample","customer":"sample","event_id":"sample"}]}',
            ),
        )
        self.assertEqual(requests, ["POST /api/v2/events/ingest"])

    def test_amend(self) -> None:
        client, requests = mock(
            200, "application/json", '{"ingested_at":"2023-12-31T23:59:59.999-05:30"}'
        )
        call(
            client.events.amend,
            "id",
            body=decode(
                AmendEvent,
                '{"customer":"sample","properties":{"alpha":"sample"},"timestamp":"2024-03-15T10:30:45.123+02:00"}',
            ),
        )
        self.assertEqual(requests, ["POST /api/v2/events/id/amend"])

    def test_void(self) -> None:
        client, requests = mock(
            200, "application/json", '{"ingested_at":"2023-12-31T23:59:59.999-05:30"}'
        )
        call(client.events.void, "id", body=decode(VoidEvent, '{"customer":"sample"}'))
        self.assertEqual(requests, ["POST /api/v2/events/id/void"])
