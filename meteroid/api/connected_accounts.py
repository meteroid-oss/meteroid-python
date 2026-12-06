# this file is @generated
"""Connected accounts API."""

from __future__ import annotations

import builtins
import typing as t

from .. import models as _models
from ..models import (
    ConnectedAccount,
    ConnectedAccountList,
    ConnectionStatus,
    CountryCode,
    CreateConnectedAccount,
    CreatedConnectedAccount,
    CreateOnboardingLink,
    OnboardingLink,
    OnboardingMode,
    OnboardingModeLiteral,
    Order,
    OrderLiteral,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncConnectedAccountsListPage,
    ConnectedAccountsListPage,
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


class AsyncConnectedAccounts(ApiBaseAsync):
    """Connected accounts API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncConnectedAccountsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncConnectedAccountsWithRawResponse(self)

    def list(
        self,
        *,
        status: builtins.list[ConnectionStatus] | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[ConnectedAccount, AsyncConnectedAccountsListPage]:
        """List connected accounts

        Plan feature.

        The platform's accounts newest first unless `order=asc`, paged in SQL.

        :param status: Only the accounts in one of these statuses: repeat the parameter for several (`?status=pending&status=active`).
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> ConnectedAccountList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/connected-accounts",
                    query_params=serialize_query_params(
                        {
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
            return decode_response(response, ConnectedAccountList)

        paging = CursorPaging[ConnectedAccountList, ConnectedAccount](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncConnectedAccountsListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        *,
        country: CountryCode | None | Unset = UNSET,
        email: str | None | Unset = UNSET,
        metadata: dict[str, t.Any] | None | Unset = UNSET,
        mode: OnboardingMode | OnboardingModeLiteral | str | None | Unset = UNSET,
        organization_name: str | None | Unset = UNSET,
        redirect_url: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CreatedConnectedAccount:
        """Create a connected account

        Plan feature.

        A pending express account and the link its owner onboards with, which creates its
        organization. The link is a credential: a retry under the same `Idempotency-Key` creates no
        other account and does not answer the link again; make a new one with `POST …/onboarding-links`.

        :param country: The organization's country, ISO 3166-1 alpha-2.
        :param email: Who is invited to onboard; a platform has one pending account per email.
        :param metadata: A JSON object of the platform's own, read back on the account.
        :param mode: `express` (the platform's API key acts for it) when left out, or `full` (its owner also signs in).
        :param organization_name: The organization onboarding creates.
        :param redirect_url: Where the onboarding page links back to: an absolute http(s) URL.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/connected-accounts",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateConnectedAccount(
                        country=country,
                        email=email,
                        metadata=metadata,
                        mode=mode,
                        organization_name=organization_name,
                        redirect_url=redirect_url,
                    ),
                    CreateConnectedAccount,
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
        return decode_response(response, CreatedConnectedAccount)

    async def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ConnectedAccount:
        """Get a connected account

        Plan feature.

        One of the platform's accounts, by id, revoked ones included."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/connected-accounts/{id}",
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
        return decode_response(response, ConnectedAccount)

    async def disconnect(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Disconnect a connected account

        Plan feature.

        The account is revoked and every token issued for its organization stops working; it still
        reads, `revoked`. Disconnecting a revoked account answers `204` again."""
        await self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/connected-accounts/{id}",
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

    async def create_onboarding_link(
        self,
        id: str,
        *,
        redirect_url: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> OnboardingLink:
        """Create an onboarding link

        Plan feature.

        A new link for the account's owner; any unused one stops working. The body is optional.

        :param redirect_url: Where the onboarding page links back to: an absolute http(s) URL; none when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/connected-accounts/{id}/onboarding-links",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateOnboardingLink(
                        redirect_url=redirect_url,
                    ),
                    CreateOnboardingLink,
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
        return decode_response(response, OnboardingLink)


class AsyncConnectedAccountsWithRawResponse:
    """The methods of :class:`AsyncConnectedAccounts`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncConnectedAccounts) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.disconnect = async_to_raw_response_wrapper(resource.disconnect)
        self.create_onboarding_link = async_to_raw_response_wrapper(
            resource.create_onboarding_link
        )


class ConnectedAccounts(ApiBaseSync):
    """Connected accounts API."""

    @property
    def with_raw_response(self) -> ConnectedAccountsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return ConnectedAccountsWithRawResponse(self)

    def list(
        self,
        *,
        status: builtins.list[ConnectionStatus] | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ConnectedAccountsListPage:
        """List connected accounts

        Plan feature.

        The platform's accounts newest first unless `order=asc`, paged in SQL.

        :param status: Only the accounts in one of these statuses: repeat the parameter for several (`?status=pending&status=active`).
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> ConnectedAccountList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/connected-accounts",
                    query_params=serialize_query_params(
                        {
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
            return decode_response(response, ConnectedAccountList)

        paging = CursorPaging[ConnectedAccountList, ConnectedAccount](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return ConnectedAccountsListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        country: CountryCode | None | Unset = UNSET,
        email: str | None | Unset = UNSET,
        metadata: dict[str, t.Any] | None | Unset = UNSET,
        mode: OnboardingMode | OnboardingModeLiteral | str | None | Unset = UNSET,
        organization_name: str | None | Unset = UNSET,
        redirect_url: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CreatedConnectedAccount:
        """Create a connected account

        Plan feature.

        A pending express account and the link its owner onboards with, which creates its
        organization. The link is a credential: a retry under the same `Idempotency-Key` creates no
        other account and does not answer the link again; make a new one with `POST …/onboarding-links`.

        :param country: The organization's country, ISO 3166-1 alpha-2.
        :param email: Who is invited to onboard; a platform has one pending account per email.
        :param metadata: A JSON object of the platform's own, read back on the account.
        :param mode: `express` (the platform's API key acts for it) when left out, or `full` (its owner also signs in).
        :param organization_name: The organization onboarding creates.
        :param redirect_url: Where the onboarding page links back to: an absolute http(s) URL.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/connected-accounts",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateConnectedAccount(
                        country=country,
                        email=email,
                        metadata=metadata,
                        mode=mode,
                        organization_name=organization_name,
                        redirect_url=redirect_url,
                    ),
                    CreateConnectedAccount,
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
        return decode_response(response, CreatedConnectedAccount)

    def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ConnectedAccount:
        """Get a connected account

        Plan feature.

        One of the platform's accounts, by id, revoked ones included."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/connected-accounts/{id}",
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
        return decode_response(response, ConnectedAccount)

    def disconnect(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Disconnect a connected account

        Plan feature.

        The account is revoked and every token issued for its organization stops working; it still
        reads, `revoked`. Disconnecting a revoked account answers `204` again."""
        self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/connected-accounts/{id}",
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

    def create_onboarding_link(
        self,
        id: str,
        *,
        redirect_url: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> OnboardingLink:
        """Create an onboarding link

        Plan feature.

        A new link for the account's owner; any unused one stops working. The body is optional.

        :param redirect_url: Where the onboarding page links back to: an absolute http(s) URL; none when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/connected-accounts/{id}/onboarding-links",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateOnboardingLink(
                        redirect_url=redirect_url,
                    ),
                    CreateOnboardingLink,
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
        return decode_response(response, OnboardingLink)


class ConnectedAccountsWithRawResponse:
    """The methods of :class:`ConnectedAccounts`, returning an :class:`APIResponse`."""

    def __init__(self, resource: ConnectedAccounts) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.disconnect = to_raw_response_wrapper(resource.disconnect)
        self.create_onboarding_link = to_raw_response_wrapper(
            resource.create_onboarding_link
        )
