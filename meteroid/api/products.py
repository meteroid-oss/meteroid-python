# this file is @generated
"""Products API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    CreateProduct,
    EntitlementInput,
    Order,
    OrderLiteral,
    Product,
    ProductList,
    UpdateProduct,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncProductsListPage,
    ProductsListPage,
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
    from ..models import (
        EntitlementInputParam,
    )


class AsyncProducts(ApiBaseAsync):
    """Products API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncProductsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncProductsWithRawResponse(self)

    def list(
        self,
        *,
        family: str | None = None,
        include_archived: bool | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[Product, AsyncProductsListPage]:
        """List products

        The tenant's products, newest first unless `order=asc`, paged by cursor, narrowed to one
        `family`. Archived ones are left out unless `include_archived`.

        :param family: Only the products of this family, by code or id.
        :param include_archived: Archived products too.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> ProductList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/products",
                    query_params=serialize_query_params(
                        {
                            "family": family,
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
            return decode_response(response, ProductList)

        paging = CursorPaging[ProductList, Product](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncProductsListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        *,
        name: str,
        code: str | None | Unset = UNSET,
        color: str | None | Unset = UNSET,
        description: str | None | Unset = UNSET,
        family: str | None | Unset = UNSET,
        icon: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Product:
        """Create a product

        In the family named (live), else the tenant's default family. It grants nothing yet: its
        features are made with `POST /features`, then its entitlements set with
        `PATCH /products/{id_or_code}`.

        :param code: Unique per tenant, immutable; the name's slug when left out.
        :param color: A color token (`slate`, `blue`, `green`, `amber`, `red`, `violet`, `pink`, `teal`).
        :param description: 4,096 characters at most.
        :param family: The product family, by code or id, live; the default family when left out.
        :param icon: A lucide icon name the dashboard ships (`box`, `cpu`, `users`…).
        :param name: 1 to 255 characters.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/products",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateProduct(
                        code=code,
                        color=color,
                        description=description,
                        family=family,
                        icon=icon,
                        name=name,
                    ),
                    CreateProduct,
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
        return decode_response(response, Product)

    async def retrieve(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Product:
        """Get a product

        By id or code, archived or not, with what it grants."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/products/{id_or_code}",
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
        return decode_response(response, Product)

    async def update(
        self,
        id_or_code: str,
        *,
        color: str | None | Unset = UNSET,
        description: str | None | Unset = UNSET,
        entitlements: t.Sequence[EntitlementInput | EntitlementInputParam]
        | None
        | Unset = UNSET,
        icon: str | None | Unset = UNSET,
        name: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Product:
        """Update a product

        A JSON merge patch; the code never changes.

        :param color: A color token (`slate`, `blue`, `green`, `amber`, `red`, `violet`, `pink`, `teal`).
        :param description: 4,096 characters at most.
        :param entitlements: The default rows of its features, replaced together: each names one of its features, and one of its features left out loses its defaults. Features are made with their product (`POST /features`).
        :param icon: A lucide icon name the dashboard ships (`box`, `cpu`, `users`…).
        :param name: 1 to 255 characters; it cannot be cleared."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/products/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateProduct(
                        color=color,
                        description=description,
                        entitlements=entitlements,
                        icon=icon,
                        name=name,
                    ),
                    UpdateProduct,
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
        return decode_response(response, Product)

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
    ) -> Product:
        """Archive a product

        Off the catalog for new charges; the charges billing it keep billing it.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/products/{id_or_code}/archive",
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
        return decode_response(response, Product)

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
    ) -> Product:
        """Unarchive a product

        Back on the catalog for new charges. Unarchiving a live product changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/products/{id_or_code}/unarchive",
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
        return decode_response(response, Product)


class AsyncProductsWithRawResponse:
    """The methods of :class:`AsyncProducts`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncProducts) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.archive = async_to_raw_response_wrapper(resource.archive)
        self.unarchive = async_to_raw_response_wrapper(resource.unarchive)


class Products(ApiBaseSync):
    """Products API."""

    @property
    def with_raw_response(self) -> ProductsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return ProductsWithRawResponse(self)

    def list(
        self,
        *,
        family: str | None = None,
        include_archived: bool | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ProductsListPage:
        """List products

        The tenant's products, newest first unless `order=asc`, paged by cursor, narrowed to one
        `family`. Archived ones are left out unless `include_archived`.

        :param family: Only the products of this family, by code or id.
        :param include_archived: Archived products too.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> ProductList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/products",
                    query_params=serialize_query_params(
                        {
                            "family": family,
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
            return decode_response(response, ProductList)

        paging = CursorPaging[ProductList, Product](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return ProductsListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        name: str,
        code: str | None | Unset = UNSET,
        color: str | None | Unset = UNSET,
        description: str | None | Unset = UNSET,
        family: str | None | Unset = UNSET,
        icon: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Product:
        """Create a product

        In the family named (live), else the tenant's default family. It grants nothing yet: its
        features are made with `POST /features`, then its entitlements set with
        `PATCH /products/{id_or_code}`.

        :param code: Unique per tenant, immutable; the name's slug when left out.
        :param color: A color token (`slate`, `blue`, `green`, `amber`, `red`, `violet`, `pink`, `teal`).
        :param description: 4,096 characters at most.
        :param family: The product family, by code or id, live; the default family when left out.
        :param icon: A lucide icon name the dashboard ships (`box`, `cpu`, `users`…).
        :param name: 1 to 255 characters.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/products",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateProduct(
                        code=code,
                        color=color,
                        description=description,
                        family=family,
                        icon=icon,
                        name=name,
                    ),
                    CreateProduct,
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
        return decode_response(response, Product)

    def retrieve(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Product:
        """Get a product

        By id or code, archived or not, with what it grants."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/products/{id_or_code}",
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
        return decode_response(response, Product)

    def update(
        self,
        id_or_code: str,
        *,
        color: str | None | Unset = UNSET,
        description: str | None | Unset = UNSET,
        entitlements: t.Sequence[EntitlementInput | EntitlementInputParam]
        | None
        | Unset = UNSET,
        icon: str | None | Unset = UNSET,
        name: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Product:
        """Update a product

        A JSON merge patch; the code never changes.

        :param color: A color token (`slate`, `blue`, `green`, `amber`, `red`, `violet`, `pink`, `teal`).
        :param description: 4,096 characters at most.
        :param entitlements: The default rows of its features, replaced together: each names one of its features, and one of its features left out loses its defaults. Features are made with their product (`POST /features`).
        :param icon: A lucide icon name the dashboard ships (`box`, `cpu`, `users`…).
        :param name: 1 to 255 characters; it cannot be cleared."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/products/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateProduct(
                        color=color,
                        description=description,
                        entitlements=entitlements,
                        icon=icon,
                        name=name,
                    ),
                    UpdateProduct,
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
        return decode_response(response, Product)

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
    ) -> Product:
        """Archive a product

        Off the catalog for new charges; the charges billing it keep billing it.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/products/{id_or_code}/archive",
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
        return decode_response(response, Product)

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
    ) -> Product:
        """Unarchive a product

        Back on the catalog for new charges. Unarchiving a live product changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/products/{id_or_code}/unarchive",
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
        return decode_response(response, Product)


class ProductsWithRawResponse:
    """The methods of :class:`Products`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Products) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.archive = to_raw_response_wrapper(resource.archive)
        self.unarchive = to_raw_response_wrapper(resource.unarchive)
