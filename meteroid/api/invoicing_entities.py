# this file is @generated
"""Invoicing entities API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    InvoicingEntity,
    InvoicingEntityList,
    Order,
    OrderLiteral,
)
from ..serialization import UNSET, Unset
from ._pages import (
    AsyncInvoicingEntitiesListPage,
    InvoicingEntitiesListPage,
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
    serialize_query_params,
)


class AsyncInvoicingEntities(ApiBaseAsync):
    """Invoicing entities API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncInvoicingEntitiesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncInvoicingEntitiesWithRawResponse(self)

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
    ) -> AsyncPaginator[InvoicingEntity, AsyncInvoicingEntitiesListPage]:
        """List invoicing entities

        The tenant's invoicing entities, newest first unless `order=asc`, paged by cursor. Read only:
        they are created and configured in the dashboard.

        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first. Send the same one with each page's cursor."""

        async def fetch(page_param: str | None) -> InvoicingEntityList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/invoicing-entities",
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
            return decode_response(response, InvoicingEntityList)

        paging = CursorPaging[InvoicingEntityList, InvoicingEntity](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncInvoicingEntitiesListPage._first(fetch, after, paging)
        )

    async def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> InvoicingEntity:
        """Get an invoicing entity"""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/invoicing-entities/{id}",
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
        return decode_response(response, InvoicingEntity)


class AsyncInvoicingEntitiesWithRawResponse:
    """The methods of :class:`AsyncInvoicingEntities`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncInvoicingEntities) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)


class InvoicingEntities(ApiBaseSync):
    """Invoicing entities API."""

    @property
    def with_raw_response(self) -> InvoicingEntitiesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return InvoicingEntitiesWithRawResponse(self)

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
    ) -> InvoicingEntitiesListPage:
        """List invoicing entities

        The tenant's invoicing entities, newest first unless `order=asc`, paged by cursor. Read only:
        they are created and configured in the dashboard.

        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first. Send the same one with each page's cursor."""

        def fetch(page_param: str | None) -> InvoicingEntityList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/invoicing-entities",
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
            return decode_response(response, InvoicingEntityList)

        paging = CursorPaging[InvoicingEntityList, InvoicingEntity](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return InvoicingEntitiesListPage._first(fetch, after, paging)

    def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> InvoicingEntity:
        """Get an invoicing entity"""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/invoicing-entities/{id}",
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
        return decode_response(response, InvoicingEntity)


class InvoicingEntitiesWithRawResponse:
    """The methods of :class:`InvoicingEntities`, returning an :class:`APIResponse`."""

    def __init__(self, resource: InvoicingEntities) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
