# this file is @generated
"""Oauth apps API."""

from __future__ import annotations

import builtins
import typing as t

from .. import models as _models
from ..models import (
    CreatedOAuthApp,
    CreateOAuthApp,
    OAuthApp,
    OAuthAppList,
    OAuthAppSecret,
    Order,
    OrderLiteral,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncOauthAppsListPage,
    OauthAppsListPage,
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


class AsyncOauthApps(ApiBaseAsync):
    """Oauth apps API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncOauthAppsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncOauthAppsWithRawResponse(self)

    def list(
        self,
        *,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[OAuthApp, AsyncOauthAppsListPage]:
        """List OAuth apps

        Plan feature.

        The platform's apps, newest first unless `order=asc`.

        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first. Send the same one with each page's cursor."""

        async def fetch(page_param: str | None) -> OAuthAppList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/oauth-apps",
                    query_params=serialize_query_params(
                        {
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
            return decode_response(response, OAuthAppList)

        paging = CursorPaging[OAuthAppList, OAuthApp](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncOauthAppsListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        *,
        name: str | None | Unset = UNSET,
        redirect_uris: builtins.list[str] | None = None,
        scopes: builtins.list[str] | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CreatedOAuthApp:
        """Create an OAuth app

        Plan feature.

        Answers the app with its client secret, shown this once. A retry under the same
        `Idempotency-Key` creates no other app and does not answer the secret again: rotate it.

        :param name: Shown on the consent screen; required, not blank.
        :param redirect_uris: Where the authorization endpoint may send the code back, matched exactly; one at least.
        :param scopes: The scopes the app may be granted; `connect:full` when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/oauth-apps",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateOAuthApp(
                        name=name,
                        redirect_uris=redirect_uris,
                        scopes=scopes,
                    ),
                    CreateOAuthApp,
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
        return decode_response(response, CreatedOAuthApp)

    async def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> OAuthApp:
        """Get an OAuth app

        Plan feature.

        One of the platform's apps, by id, without its client secret (only its hint)."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/oauth-apps/{id}",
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
        return decode_response(response, OAuthApp)

    async def delete(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Delete an OAuth app

        Plan feature.

        The tokens issued to it stop working."""
        await self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/oauth-apps/{id}",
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

    async def rotate_secret(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> OAuthAppSecret:
        """Rotate an OAuth app's client secret

        Plan feature.

        The previous secret stops working at once. Answered this once: a retry under the same
        `Idempotency-Key` rotates nothing and does not answer the secret again.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/oauth-apps/{id}/rotate-secret",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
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
        return decode_response(response, OAuthAppSecret)


class AsyncOauthAppsWithRawResponse:
    """The methods of :class:`AsyncOauthApps`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncOauthApps) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.delete = async_to_raw_response_wrapper(resource.delete)
        self.rotate_secret = async_to_raw_response_wrapper(resource.rotate_secret)


class OauthApps(ApiBaseSync):
    """Oauth apps API."""

    @property
    def with_raw_response(self) -> OauthAppsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return OauthAppsWithRawResponse(self)

    def list(
        self,
        *,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> OauthAppsListPage:
        """List OAuth apps

        Plan feature.

        The platform's apps, newest first unless `order=asc`.

        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first. Send the same one with each page's cursor."""

        def fetch(page_param: str | None) -> OAuthAppList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/oauth-apps",
                    query_params=serialize_query_params(
                        {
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
            return decode_response(response, OAuthAppList)

        paging = CursorPaging[OAuthAppList, OAuthApp](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return OauthAppsListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        name: str | None | Unset = UNSET,
        redirect_uris: builtins.list[str] | None = None,
        scopes: builtins.list[str] | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CreatedOAuthApp:
        """Create an OAuth app

        Plan feature.

        Answers the app with its client secret, shown this once. A retry under the same
        `Idempotency-Key` creates no other app and does not answer the secret again: rotate it.

        :param name: Shown on the consent screen; required, not blank.
        :param redirect_uris: Where the authorization endpoint may send the code back, matched exactly; one at least.
        :param scopes: The scopes the app may be granted; `connect:full` when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/oauth-apps",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateOAuthApp(
                        name=name,
                        redirect_uris=redirect_uris,
                        scopes=scopes,
                    ),
                    CreateOAuthApp,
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
        return decode_response(response, CreatedOAuthApp)

    def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> OAuthApp:
        """Get an OAuth app

        Plan feature.

        One of the platform's apps, by id, without its client secret (only its hint)."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/oauth-apps/{id}",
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
        return decode_response(response, OAuthApp)

    def delete(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Delete an OAuth app

        Plan feature.

        The tokens issued to it stop working."""
        self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/oauth-apps/{id}",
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

    def rotate_secret(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> OAuthAppSecret:
        """Rotate an OAuth app's client secret

        Plan feature.

        The previous secret stops working at once. Answered this once: a retry under the same
        `Idempotency-Key` rotates nothing and does not answer the secret again.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/oauth-apps/{id}/rotate-secret",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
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
        return decode_response(response, OAuthAppSecret)


class OauthAppsWithRawResponse:
    """The methods of :class:`OauthApps`, returning an :class:`APIResponse`."""

    def __init__(self, resource: OauthApps) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.delete = to_raw_response_wrapper(resource.delete)
        self.rotate_secret = to_raw_response_wrapper(resource.rotate_secret)
