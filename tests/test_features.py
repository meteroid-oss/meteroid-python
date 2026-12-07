# this file is @generated
# ruff: noqa: I001  (where the package sorts depends on whether it is generated yet)
import unittest

from meteroid.models import CreateFeature, UpdateFeature

from perseid_mock import call, decode, mock


class FeaturesTest(unittest.TestCase):
    def test_list(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"data":[{"archived":false,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"defaults":[{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"raise_to","feature":"sample","id":"entitlement_id_94","level":"resource_type","owner":{"id":"sample","type":"feature_everyone"},"updated_at":"2024-03-15T10:30:45.123+02:00","value":{"type":"on"}}],"id":"feature_id_47","name":"sample","status":"disabled","type":{"type":"boolean"},"updated_at":"2023-12-31T23:59:59.999-05:30"}],"has_more":true,"next_cursor":"sample"}',
        )
        call(client.features.list)
        self.assertEqual(requests, ["GET /api/v2/features"])

    def test_create(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"defaults":[{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"set","feature":"sample","id":"entitlement_id_58","level":"resource_type","owner":{"id":"sample","type":"quote"},"updated_at":"2023-12-31T23:59:59.999-05:30","value":{"type":"on"}}],"id":"feature_id_99","name":"sample","status":"disabled","type":{"type":"boolean"},"updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(
            client.features.create,
            body=decode(
                CreateFeature,
                '{"code":"sample","name":"sample","type":{"type":"boolean"}}',
            ),
        )
        self.assertEqual(requests, ["POST /api/v2/features"])

    def test_retrieve(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"defaults":[{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"set","feature":"sample","id":"entitlement_id_58","level":"resource_type","owner":{"id":"sample","type":"quote"},"updated_at":"2023-12-31T23:59:59.999-05:30","value":{"type":"on"}}],"id":"feature_id_99","name":"sample","status":"disabled","type":{"type":"boolean"},"updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.features.retrieve, "id_or_code")
        self.assertEqual(requests, ["GET /api/v2/features/id_or_code"])

    def test_update(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"defaults":[{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"set","feature":"sample","id":"entitlement_id_58","level":"resource_type","owner":{"id":"sample","type":"quote"},"updated_at":"2023-12-31T23:59:59.999-05:30","value":{"type":"on"}}],"id":"feature_id_99","name":"sample","status":"disabled","type":{"type":"boolean"},"updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.features.update, "id_or_code", body=decode(UpdateFeature, "{}"))
        self.assertEqual(requests, ["PATCH /api/v2/features/id_or_code"])

    def test_archive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"defaults":[{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"set","feature":"sample","id":"entitlement_id_58","level":"resource_type","owner":{"id":"sample","type":"quote"},"updated_at":"2023-12-31T23:59:59.999-05:30","value":{"type":"on"}}],"id":"feature_id_99","name":"sample","status":"disabled","type":{"type":"boolean"},"updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.features.archive, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/features/id_or_code/archive"])

    def test_disable(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"defaults":[{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"set","feature":"sample","id":"entitlement_id_58","level":"resource_type","owner":{"id":"sample","type":"quote"},"updated_at":"2023-12-31T23:59:59.999-05:30","value":{"type":"on"}}],"id":"feature_id_99","name":"sample","status":"disabled","type":{"type":"boolean"},"updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.features.disable, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/features/id_or_code/disable"])

    def test_enable(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"defaults":[{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"set","feature":"sample","id":"entitlement_id_58","level":"resource_type","owner":{"id":"sample","type":"quote"},"updated_at":"2023-12-31T23:59:59.999-05:30","value":{"type":"on"}}],"id":"feature_id_99","name":"sample","status":"disabled","type":{"type":"boolean"},"updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.features.enable, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/features/id_or_code/enable"])

    def test_unarchive(self) -> None:
        client, requests = mock(
            200,
            "application/json",
            '{"archived":true,"code":"sample","created_at":"2024-03-15T10:30:45.123+02:00","custom_properties":{"alpha":{"key":"value","count":3,"ratio":0.5,"flags":[true,false],"nested":{"ok":true}}},"defaults":[{"created_at":"2024-03-15T10:30:45.123+02:00","effect":"set","feature":"sample","id":"entitlement_id_58","level":"resource_type","owner":{"id":"sample","type":"quote"},"updated_at":"2023-12-31T23:59:59.999-05:30","value":{"type":"on"}}],"id":"feature_id_99","name":"sample","status":"disabled","type":{"type":"boolean"},"updated_at":"2023-12-31T23:59:59.999-05:30"}',
        )
        call(client.features.unarchive, "id_or_code")
        self.assertEqual(requests, ["POST /api/v2/features/id_or_code/unarchive"])
