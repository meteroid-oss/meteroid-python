# this file is @generated
"""Resources API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    Order,
    OrderLiteral,
    PutResource,
    Resource,
    ResourceList,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncResourcesListPage,
    ResourcesListPage,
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


class AsyncResources(ApiBaseAsync):
    """Resources API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncResourcesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncResourcesWithRawResponse(self)

    def list(
        self,
        id_or_external_id: str,
        *,
        type: str | None = None,
        include_archived: bool | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[Resource, AsyncResourcesListPage]:
        """List a customer's resources

        Its stored resources newest first unless `order=asc`, paged by cursor.

        :param type: Only resources of this type, by code or id.
        :param include_archived: Archived resources are left out unless asked.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> ResourceList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/customers/{id_or_external_id}/resources",
                    path_params={
                        "id_or_external_id": id_or_external_id,
                    },
                    query_params=serialize_query_params(
                        {
                            "type": type,
                            "include_archived": include_archived,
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
            return decode_response(response, ResourceList)

        paging = CursorPaging[ResourceList, Resource](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncResourcesListPage._first(fetch, after, paging)
        )

    async def retrieve(
        self,
        id_or_external_id: str,
        type: str,
        key: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Resource:
        """Get a customer's resource

        One of the customer's stored resources, by its type's code and its key value, archived or
        not."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/resources/{type}/{key}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "type": type,
                    "key": key,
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
        return decode_response(response, Resource)

    async def update(
        self,
        id_or_external_id: str,
        type: str,
        key: str,
        *,
        attributes: dict[str, str] | None = None,
        name: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Resource:
        """Store a customer's resource

        Creates the resource (`201`) or replaces its name and attributes (`200`); its archive is
        unchanged. Up to 10,000 per customer and type.

        :param attributes: From the type's closed lists, without the type's code."""
        response = await self._request(
            ApiRequest(
                method="put",
                path="/api/v2/customers/{id_or_external_id}/resources/{type}/{key}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "type": type,
                    "key": key,
                },
                json_body=to_json_value(
                    PutResource(
                        attributes=attributes,
                        name=name,
                    ),
                    PutResource,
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
        return decode_response(response, Resource)

    async def delete(
        self,
        id_or_external_id: str,
        type: str,
        key: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Delete a customer's resource

        Refused while a subscription (not aborted), a quote, a checkout session or an override, current
        or past, names it: archive it instead."""
        await self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/customers/{id_or_external_id}/resources/{type}/{key}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "type": type,
                    "key": key,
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

    async def archive(
        self,
        id_or_external_id: str,
        type: str,
        key: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Resource:
        """Archive a customer's resource

        It still resolves in checks, and what names it keeps working.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/resources/{type}/{key}/archive",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "type": type,
                    "key": key,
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
        return decode_response(response, Resource)

    async def unarchive(
        self,
        id_or_external_id: str,
        type: str,
        key: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Resource:
        """Unarchive a customer's resource

        It can be named by new subscriptions, quotes, checkout sessions and overrides again.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/resources/{type}/{key}/unarchive",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "type": type,
                    "key": key,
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
        return decode_response(response, Resource)


class AsyncResourcesWithRawResponse:
    """The methods of :class:`AsyncResources`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncResources) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.delete = async_to_raw_response_wrapper(resource.delete)
        self.archive = async_to_raw_response_wrapper(resource.archive)
        self.unarchive = async_to_raw_response_wrapper(resource.unarchive)


class Resources(ApiBaseSync):
    """Resources API."""

    @property
    def with_raw_response(self) -> ResourcesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return ResourcesWithRawResponse(self)

    def list(
        self,
        id_or_external_id: str,
        *,
        type: str | None = None,
        include_archived: bool | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ResourcesListPage:
        """List a customer's resources

        Its stored resources newest first unless `order=asc`, paged by cursor.

        :param type: Only resources of this type, by code or id.
        :param include_archived: Archived resources are left out unless asked.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> ResourceList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/customers/{id_or_external_id}/resources",
                    path_params={
                        "id_or_external_id": id_or_external_id,
                    },
                    query_params=serialize_query_params(
                        {
                            "type": type,
                            "include_archived": include_archived,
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
            return decode_response(response, ResourceList)

        paging = CursorPaging[ResourceList, Resource](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return ResourcesListPage._first(fetch, after, paging)

    def retrieve(
        self,
        id_or_external_id: str,
        type: str,
        key: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Resource:
        """Get a customer's resource

        One of the customer's stored resources, by its type's code and its key value, archived or
        not."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/resources/{type}/{key}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "type": type,
                    "key": key,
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
        return decode_response(response, Resource)

    def update(
        self,
        id_or_external_id: str,
        type: str,
        key: str,
        *,
        attributes: dict[str, str] | None = None,
        name: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Resource:
        """Store a customer's resource

        Creates the resource (`201`) or replaces its name and attributes (`200`); its archive is
        unchanged. Up to 10,000 per customer and type.

        :param attributes: From the type's closed lists, without the type's code."""
        response = self._request(
            ApiRequest(
                method="put",
                path="/api/v2/customers/{id_or_external_id}/resources/{type}/{key}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "type": type,
                    "key": key,
                },
                json_body=to_json_value(
                    PutResource(
                        attributes=attributes,
                        name=name,
                    ),
                    PutResource,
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
        return decode_response(response, Resource)

    def delete(
        self,
        id_or_external_id: str,
        type: str,
        key: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Delete a customer's resource

        Refused while a subscription (not aborted), a quote, a checkout session or an override, current
        or past, names it: archive it instead."""
        self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/customers/{id_or_external_id}/resources/{type}/{key}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "type": type,
                    "key": key,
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

    def archive(
        self,
        id_or_external_id: str,
        type: str,
        key: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Resource:
        """Archive a customer's resource

        It still resolves in checks, and what names it keeps working.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/resources/{type}/{key}/archive",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "type": type,
                    "key": key,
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
        return decode_response(response, Resource)

    def unarchive(
        self,
        id_or_external_id: str,
        type: str,
        key: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Resource:
        """Unarchive a customer's resource

        It can be named by new subscriptions, quotes, checkout sessions and overrides again.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/resources/{type}/{key}/unarchive",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "type": type,
                    "key": key,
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
        return decode_response(response, Resource)


class ResourcesWithRawResponse:
    """The methods of :class:`Resources`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Resources) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.delete = to_raw_response_wrapper(resource.delete)
        self.archive = to_raw_response_wrapper(resource.archive)
        self.unarchive = to_raw_response_wrapper(resource.unarchive)
