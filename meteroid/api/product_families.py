# this file is @generated
"""Product families API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    CreateProductFamily,
    Order,
    OrderLiteral,
    ProductFamily,
    ProductFamilyList,
    UpdateProductFamily,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncProductFamiliesListPage,
    ProductFamiliesListPage,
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


class AsyncProductFamilies(ApiBaseAsync):
    """Product families API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncProductFamiliesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncProductFamiliesWithRawResponse(self)

    def list(
        self,
        *,
        include_archived: bool | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[ProductFamily, AsyncProductFamiliesListPage]:
        """List product families

        The tenant's product families newest first unless `order=asc`, paged by cursor. Archived ones
        are left out unless `include_archived`.

        :param include_archived: Archived families too.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> ProductFamilyList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/product-families",
                    query_params=serialize_query_params(
                        {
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
            return decode_response(response, ProductFamilyList)

        paging = CursorPaging[ProductFamilyList, ProductFamily](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncProductFamiliesListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        *,
        name: str,
        code: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ProductFamily:
        """Create a product family

        A new product line, live, taking products, plans and metrics.

        :param code: Unique per tenant, immutable; the name's slug when left out.
        :param name: 1 to 255 characters.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/product-families",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateProductFamily(
                        code=code,
                        name=name,
                    ),
                    CreateProductFamily,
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
        return decode_response(response, ProductFamily)

    async def retrieve(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ProductFamily:
        """Get a product family

        By id or code, archived or not."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/product-families/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, ProductFamily)

    async def update(
        self,
        id_or_code: str,
        *,
        name: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ProductFamily:
        """Update a product family

        A JSON merge patch of its name; the code never changes.

        :param name: 1 to 255 characters; left out, unchanged."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/product-families/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateProductFamily(
                        name=name,
                    ),
                    UpdateProductFamily,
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
        return decode_response(response, ProductFamily)

    async def archive(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ProductFamily:
        """Archive a product family

        Off the catalog for new products, plans and metrics; what is in it keeps selling and
        billing, and its pricing page is still read.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/product-families/{id_or_code}/archive",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, ProductFamily)

    async def unarchive(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ProductFamily:
        """Unarchive a product family

        It takes new products, plans and metrics again. Unarchiving a live family changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/product-families/{id_or_code}/unarchive",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, ProductFamily)


class AsyncProductFamiliesWithRawResponse:
    """The methods of :class:`AsyncProductFamilies`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncProductFamilies) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.archive = async_to_raw_response_wrapper(resource.archive)
        self.unarchive = async_to_raw_response_wrapper(resource.unarchive)


class ProductFamilies(ApiBaseSync):
    """Product families API."""

    @property
    def with_raw_response(self) -> ProductFamiliesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return ProductFamiliesWithRawResponse(self)

    def list(
        self,
        *,
        include_archived: bool | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ProductFamiliesListPage:
        """List product families

        The tenant's product families newest first unless `order=asc`, paged by cursor. Archived ones
        are left out unless `include_archived`.

        :param include_archived: Archived families too.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> ProductFamilyList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/product-families",
                    query_params=serialize_query_params(
                        {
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
            return decode_response(response, ProductFamilyList)

        paging = CursorPaging[ProductFamilyList, ProductFamily](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return ProductFamiliesListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        name: str,
        code: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ProductFamily:
        """Create a product family

        A new product line, live, taking products, plans and metrics.

        :param code: Unique per tenant, immutable; the name's slug when left out.
        :param name: 1 to 255 characters.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/product-families",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateProductFamily(
                        code=code,
                        name=name,
                    ),
                    CreateProductFamily,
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
        return decode_response(response, ProductFamily)

    def retrieve(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ProductFamily:
        """Get a product family

        By id or code, archived or not."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/product-families/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, ProductFamily)

    def update(
        self,
        id_or_code: str,
        *,
        name: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ProductFamily:
        """Update a product family

        A JSON merge patch of its name; the code never changes.

        :param name: 1 to 255 characters; left out, unchanged."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/product-families/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateProductFamily(
                        name=name,
                    ),
                    UpdateProductFamily,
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
        return decode_response(response, ProductFamily)

    def archive(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ProductFamily:
        """Archive a product family

        Off the catalog for new products, plans and metrics; what is in it keeps selling and
        billing, and its pricing page is still read.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/product-families/{id_or_code}/archive",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, ProductFamily)

    def unarchive(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ProductFamily:
        """Unarchive a product family

        It takes new products, plans and metrics again. Unarchiving a live family changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/product-families/{id_or_code}/unarchive",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, ProductFamily)


class ProductFamiliesWithRawResponse:
    """The methods of :class:`ProductFamilies`, returning an :class:`APIResponse`."""

    def __init__(self, resource: ProductFamilies) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.archive = to_raw_response_wrapper(resource.archive)
        self.unarchive = to_raw_response_wrapper(resource.unarchive)
