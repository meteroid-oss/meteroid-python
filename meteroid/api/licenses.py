# this file is @generated
"""Licenses API."""

from __future__ import annotations

import builtins
import typing as t

from .. import models as _models
from ..models import (
    ActivationCode,
    CreateLicense,
    IssuedLicenseResponse,
    License,
    LicenseDelivery,
    LicenseDeliveryLiteral,
    LicenseList,
    LicenseStatus,
    OfflineLicense,
    Order,
    OrderLiteral,
    RevokeLicense,
    SigningKeys,
    SignOfflineLicense,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncLicensesListPage,
    LicensesListPage,
)
from ._pagination import (
    AsyncPaginator,
    CursorPaging,
)
from ._response import async_to_raw_response_wrapper, to_raw_response_wrapper
from .common import (
    ApiBaseAsync,
    ApiBaseSync,
    ApiRequest,
    Timeout,
    decode_response,
    header_value,
    serialize_query_params,
)

if t.TYPE_CHECKING:
    pass


class AsyncLicenses(ApiBaseAsync):
    """Licenses API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncLicensesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncLicensesWithRawResponse(self)

    def list(
        self,
        *,
        customer: str | None = None,
        subscription: str | None = None,
        status: builtins.list[LicenseStatus] | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[License, AsyncLicensesListPage]:
        """List licenses

        Plan feature.

        Newest first unless `order=asc`, paged in SQL. Revoked licenses are left out unless asked.

        :param customer: Only the customer's, by id or external id.
        :param subscription: Only those tied to this subscription, by id or external id.
        :param status: Only the licenses in one of these statuses (repeat the parameter for several); every license but the revoked ones when left out.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> LicenseList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/licenses",
                    query_params=serialize_query_params(
                        {
                            "customer": customer,
                            "subscription": subscription,
                            "status": status,
                            "limit": limit,
                            "after": page_param,
                            "order": order,
                        },
                    ),
                    error_types={
                        "default": _models.Problem,
                    },
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    max_retries=max_retries,
                )
            )
            return decode_response(response, LicenseList)

        paging = CursorPaging[LicenseList, License](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncLicensesListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        *,
        customer: str | None | Unset = UNSET,
        delivery: LicenseDelivery | LicenseDeliveryLiteral | str | None | Unset = UNSET,
        ephemeral_hours: int | None | Unset = UNSET,
        instance_id: str | None | Unset = UNSET,
        metadata: dict[str, str] | None = None,
        subscription: str | None | Unset = UNSET,
        validity_days: int | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> IssuedLicenseResponse:
        """Issue a license

        Plan feature.

        To a customer, tied to one of its subscriptions or not. Online, it is pending until the
        installation activates it with the answered code; offline, it is answered signed; ephemeral,
        its reusable code is answered. The code or the signed license is answered this once: a retry
        under the same `Idempotency-Key` issues no other license and answers neither.

        :param customer: The customer, by id or external id.
        :param delivery: `online` when left out.
        :param ephemeral_hours: Ephemeral only, and required: each activation's lifetime, 1 to 24 hours.
        :param instance_id: Offline only: the installation's id as it reports it, up to 255 characters without spaces. The license names it and stays bound to it; without one it is bound to none.
        :param metadata: Signed into the license as is, for the licensed software to read: at most 20 entries, keys of 1 to 64 characters among `a-z`, `0-9`, `_`, `.` and `-`, values up to 256 characters. Reserved: `environment` only takes `non_production`.
        :param subscription: One of the customer's subscriptions, by id or external id: the license is renewed while it is paid and carries its plan's entitlements. It must entitle the customer (active or in trial).
        :param validity_days: Online: each token's lifetime, 1 to 31 days, 7 by default. Offline: the license's, 1 to 400 days, 365 by default. Not for an ephemeral license.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/licenses",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateLicense(
                        customer=customer,
                        delivery=delivery,
                        ephemeral_hours=ephemeral_hours,
                        instance_id=instance_id,
                        metadata=metadata,
                        subscription=subscription,
                        validity_days=validity_days,
                    ),
                    CreateLicense,
                ),
                error_types={
                    "default": _models.Problem,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )
        return decode_response(response, IssuedLicenseResponse)

    async def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> License:
        """Get a license

        Plan feature.

        By id, revoked ones included, without its activation code: read it with `GET
        …/activation-code`."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/licenses/{id}",
                path_params={
                    "id": id,
                },
                error_types={
                    "default": _models.Problem,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )
        return decode_response(response, License)

    async def retrieve_activation_code(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ActivationCode:
        """Get a license's activation code

        Plan feature.

        Until the license is activated or revoked; an ephemeral license's, until it is revoked."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/licenses/{id}/activation-code",
                path_params={
                    "id": id,
                },
                error_types={
                    "default": _models.Problem,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )
        return decode_response(response, ActivationCode)

    async def revoke(
        self,
        id: str,
        *,
        immediately: bool | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> License:
        """Revoke a license

        Plan feature.

        It is not renewed again; with `immediately`, the installation drops it on its next refresh.
        Revoking a revoked license changes nothing, but to stop at once one left to run out. The body
        is optional.

        :param immediately: Stop at once: the installation drops its license on its next refresh. Otherwise it keeps working until it expires, and is not renewed. False by default.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/licenses/{id}/revoke",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    RevokeLicense(
                        immediately=immediately,
                    ),
                    RevokeLicense,
                ),
                error_types={
                    "default": _models.Problem,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )
        return decode_response(response, License)

    async def sign_offline(
        self,
        id: str,
        *,
        instance_id: str | None | Unset = UNSET,
        validity_days: int | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> OfflineLicense:
        """Sign an offline license

        Plan feature.

        A long-lived license for an air-gapped installation, signed from an existing license (to
        renew an offline license before it expires, say). Given an installation id, the license is
        bound to it; a license bound already is signed for its installation only. Answered this
        once: a retry under the same `Idempotency-Key` answers no signed license; sign another.

        :param instance_id: The installation's id as it reports it: the license names it and stays bound to it. A license bound already is signed for its installation only.
        :param validity_days: The signed license's lifetime, 1 to 400 days.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/licenses/{id}/sign-offline",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    SignOfflineLicense(
                        instance_id=instance_id,
                        validity_days=validity_days,
                    ),
                    SignOfflineLicense,
                ),
                error_types={
                    "default": _models.Problem,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )
        return decode_response(response, OfflineLicense)

    async def list_signing_keys(
        self,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> SigningKeys:
        """Get the licensing signing keys

        Plan feature.

        The keys licenses are signed with, and the public endpoints installations talk to."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/licensing/signing-keys",
                error_types={
                    "default": _models.Problem,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )
        return decode_response(response, SigningKeys)


class AsyncLicensesWithRawResponse:
    """The methods of :class:`AsyncLicenses`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncLicenses) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.retrieve_activation_code = async_to_raw_response_wrapper(
            resource.retrieve_activation_code
        )
        self.revoke = async_to_raw_response_wrapper(resource.revoke)
        self.sign_offline = async_to_raw_response_wrapper(resource.sign_offline)
        self.list_signing_keys = async_to_raw_response_wrapper(
            resource.list_signing_keys
        )


class Licenses(ApiBaseSync):
    """Licenses API."""

    @property
    def with_raw_response(self) -> LicensesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return LicensesWithRawResponse(self)

    def list(
        self,
        *,
        customer: str | None = None,
        subscription: str | None = None,
        status: builtins.list[LicenseStatus] | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> LicensesListPage:
        """List licenses

        Plan feature.

        Newest first unless `order=asc`, paged in SQL. Revoked licenses are left out unless asked.

        :param customer: Only the customer's, by id or external id.
        :param subscription: Only those tied to this subscription, by id or external id.
        :param status: Only the licenses in one of these statuses (repeat the parameter for several); every license but the revoked ones when left out.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> LicenseList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/licenses",
                    query_params=serialize_query_params(
                        {
                            "customer": customer,
                            "subscription": subscription,
                            "status": status,
                            "limit": limit,
                            "after": page_param,
                            "order": order,
                        },
                    ),
                    error_types={
                        "default": _models.Problem,
                    },
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    max_retries=max_retries,
                )
            )
            return decode_response(response, LicenseList)

        paging = CursorPaging[LicenseList, License](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return LicensesListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        customer: str | None | Unset = UNSET,
        delivery: LicenseDelivery | LicenseDeliveryLiteral | str | None | Unset = UNSET,
        ephemeral_hours: int | None | Unset = UNSET,
        instance_id: str | None | Unset = UNSET,
        metadata: dict[str, str] | None = None,
        subscription: str | None | Unset = UNSET,
        validity_days: int | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> IssuedLicenseResponse:
        """Issue a license

        Plan feature.

        To a customer, tied to one of its subscriptions or not. Online, it is pending until the
        installation activates it with the answered code; offline, it is answered signed; ephemeral,
        its reusable code is answered. The code or the signed license is answered this once: a retry
        under the same `Idempotency-Key` issues no other license and answers neither.

        :param customer: The customer, by id or external id.
        :param delivery: `online` when left out.
        :param ephemeral_hours: Ephemeral only, and required: each activation's lifetime, 1 to 24 hours.
        :param instance_id: Offline only: the installation's id as it reports it, up to 255 characters without spaces. The license names it and stays bound to it; without one it is bound to none.
        :param metadata: Signed into the license as is, for the licensed software to read: at most 20 entries, keys of 1 to 64 characters among `a-z`, `0-9`, `_`, `.` and `-`, values up to 256 characters. Reserved: `environment` only takes `non_production`.
        :param subscription: One of the customer's subscriptions, by id or external id: the license is renewed while it is paid and carries its plan's entitlements. It must entitle the customer (active or in trial).
        :param validity_days: Online: each token's lifetime, 1 to 31 days, 7 by default. Offline: the license's, 1 to 400 days, 365 by default. Not for an ephemeral license.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/licenses",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateLicense(
                        customer=customer,
                        delivery=delivery,
                        ephemeral_hours=ephemeral_hours,
                        instance_id=instance_id,
                        metadata=metadata,
                        subscription=subscription,
                        validity_days=validity_days,
                    ),
                    CreateLicense,
                ),
                error_types={
                    "default": _models.Problem,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )
        return decode_response(response, IssuedLicenseResponse)

    def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> License:
        """Get a license

        Plan feature.

        By id, revoked ones included, without its activation code: read it with `GET
        …/activation-code`."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/licenses/{id}",
                path_params={
                    "id": id,
                },
                error_types={
                    "default": _models.Problem,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )
        return decode_response(response, License)

    def retrieve_activation_code(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ActivationCode:
        """Get a license's activation code

        Plan feature.

        Until the license is activated or revoked; an ephemeral license's, until it is revoked."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/licenses/{id}/activation-code",
                path_params={
                    "id": id,
                },
                error_types={
                    "default": _models.Problem,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )
        return decode_response(response, ActivationCode)

    def revoke(
        self,
        id: str,
        *,
        immediately: bool | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> License:
        """Revoke a license

        Plan feature.

        It is not renewed again; with `immediately`, the installation drops it on its next refresh.
        Revoking a revoked license changes nothing, but to stop at once one left to run out. The body
        is optional.

        :param immediately: Stop at once: the installation drops its license on its next refresh. Otherwise it keeps working until it expires, and is not renewed. False by default.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/licenses/{id}/revoke",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    RevokeLicense(
                        immediately=immediately,
                    ),
                    RevokeLicense,
                ),
                error_types={
                    "default": _models.Problem,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )
        return decode_response(response, License)

    def sign_offline(
        self,
        id: str,
        *,
        instance_id: str | None | Unset = UNSET,
        validity_days: int | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> OfflineLicense:
        """Sign an offline license

        Plan feature.

        A long-lived license for an air-gapped installation, signed from an existing license (to
        renew an offline license before it expires, say). Given an installation id, the license is
        bound to it; a license bound already is signed for its installation only. Answered this
        once: a retry under the same `Idempotency-Key` answers no signed license; sign another.

        :param instance_id: The installation's id as it reports it: the license names it and stays bound to it. A license bound already is signed for its installation only.
        :param validity_days: The signed license's lifetime, 1 to 400 days.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/licenses/{id}/sign-offline",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    SignOfflineLicense(
                        instance_id=instance_id,
                        validity_days=validity_days,
                    ),
                    SignOfflineLicense,
                ),
                error_types={
                    "default": _models.Problem,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )
        return decode_response(response, OfflineLicense)

    def list_signing_keys(
        self,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> SigningKeys:
        """Get the licensing signing keys

        Plan feature.

        The keys licenses are signed with, and the public endpoints installations talk to."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/licensing/signing-keys",
                error_types={
                    "default": _models.Problem,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )
        return decode_response(response, SigningKeys)


class LicensesWithRawResponse:
    """The methods of :class:`Licenses`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Licenses) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.retrieve_activation_code = to_raw_response_wrapper(
            resource.retrieve_activation_code
        )
        self.revoke = to_raw_response_wrapper(resource.revoke)
        self.sign_offline = to_raw_response_wrapper(resource.sign_offline)
        self.list_signing_keys = to_raw_response_wrapper(resource.list_signing_keys)
