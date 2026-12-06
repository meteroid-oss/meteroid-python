# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreateOAuthApp

from perseid_mock import call, decode, mock


class OauthAppsTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"active":false,"client_id":"sample","client_secret_hint":"sample","created_at":"2024-03-15T10:30:45.123+02:00","id":"o_auth_app_id_67","name":"sample","redirect_uris":["sample"],"scopes":["sample"],"updated_at":"2023-12-31T23:59:59.999-05:30"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.oauth_apps.list)
        self.assertEqual(requests, ["GET /api/v2/oauth-apps"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"active":false,"client_id":"sample","client_secret_hint":"sample","created_at":"2024-03-15T10:30:45.123+02:00","id":"o_auth_app_id_47","name":"sample","redirect_uris":["sample"],"scopes":["sample"],"updated_at":"2023-12-31T23:59:59.999-05:30","client_secret":"sample"}',
        )
        call(client.oauth_apps.create, body=decode(CreateOAuthApp, "{}"))
        self.assertEqual(requests, ["POST /api/v2/oauth-apps"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"active":false,"client_id":"sample","client_secret_hint":"sample","created_at":"2024-03-15T10:30:45.123+02:00","id":"o_auth_app_id_47","name":"sample","redirect_uris":["sample"],"scopes":["sample"],"updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.oauth_apps.retrieve, "id")
        self.assertEqual(requests, ["GET /api/v2/oauth-apps/id"])

    def test_delete(self) -> None:
        client, requests = mock(204, None, "")
        call(client.oauth_apps.delete, "id")
        self.assertEqual(requests, ["DELETE /api/v2/oauth-apps/id"])

    def test_rotate_secret(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"client_secret":"sample","client_secret_hint":"sample"}',
        )
        call(client.oauth_apps.rotate_secret, "id")
        self.assertEqual(requests, ["POST /api/v2/oauth-apps/id/rotate-secret"])
