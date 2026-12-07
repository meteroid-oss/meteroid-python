# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import OtlpTraces

from perseid_mock import call, decode, mock


class AiTest(unittest.TestCase):
    def test_export_traces(self) -> None:
        client, requests = mock(200, "application/json", '"otlp_traces_response_0"')
        call(client.ai.export_traces, body=decode(OtlpTraces, '"otlp_traces_0"'))
        self.assertEqual(requests, ["POST /api/v2/events/otlp/v1/traces"])
