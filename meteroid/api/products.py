# this file is @generated
"""Products API."""

from __future__ import annotations

import functools
import typing as t

from .. import models as _models
from ..models import (
    CreateProductRequest,
    Product,
    ProductFamilyId,
    ProductFeeStructure,
    ProductListResponse,
    UpdateProductRequest,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncProductsListPage,
    ProductsListPage,
)
from ._pagination import (
    AsyncPaginator,
    PagePaging,
    step,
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
from .products_entitlements import (
    AsyncProductsEntitlements,
    AsyncProductsEntitlementsWithRawResponse,
    ProductsEntitlements,
    ProductsEntitlementsWithRawResponse,
)

if t.TYPE_CHECKING:
    from ..models import (
        ProductFeeStructureParam,
    )


class AsyncProducts(ApiBaseAsync):
    """Products API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncProductsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncProductsWithRawResponse(self)

    @functools.cached_property
    def entitlements(self) -> AsyncProductsEntitlements:
        """The entitlements API."""
        return AsyncProductsEntitlements(self._cfg, self._httpx_client)

    def list(
        self,
        *,
        product_family_id: ProductFamilyId | None = None,
        search: str | None = None,
        order_by: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[Product, AsyncProductsListPage]:
        """List products

        :param order_by: Sort order. Format: `column.direction`. Allowed columns: `name`, `created_at`. Direction: `asc` or `desc`. Default: `name.asc`.
        :param page: Page number (0-indexed)
        :param per_page: Number of items per page"""

        async def fetch(page_param: int | None) -> ProductListResponse:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v1/products",
                    query_params=serialize_query_params(
                        {
                            "product_family_id": product_family_id,
                            "search": search,
                            "order_by": order_by,
                            "page": page_param,
                            "per_page": per_page,
                        },
                    ),
                    error_types={
                        "default": _models.RestErrorResponse,
                    },
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    max_retries=max_retries,
                )
            )
            return decode_response(response, ProductListResponse)

        paging = PagePaging[ProductListResponse, Product](
            items=lambda body: body.data,
            total_pages=lambda body: step(
                body.pagination_meta, lambda v: v.total_pages
            ),
            first_page=0,
        )
        return AsyncPaginator(lambda: AsyncProductsListPage._first(fetch, page, paging))

    async def create(
        self,
        *,
        name: str,
        product_family_id: ProductFamilyId,
        catalog: bool | None = None,
        description: str | None | Unset = UNSET,
        fee_structure: ProductFeeStructure | ProductFeeStructureParam | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Product:
        """Create a product

        :param fee_structure: Kept and shown back while the product's charges don't bill it one way; billing reads the charges' own structure."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v1/products",
                json_body=to_json_value(
                    CreateProductRequest(
                        catalog=catalog,
                        description=description,
                        fee_structure=fee_structure,
                        name=name,
                        product_family_id=product_family_id,
                    ),
                    CreateProductRequest,
                ),
                error_types={
                    "default": _models.RestErrorResponse,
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
        product_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Product:
        """Get product details"""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v1/products/{product_id}",
                path_params={
                    "product_id": product_id,
                },
                error_types={
                    "default": _models.RestErrorResponse,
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
        product_id: str,
        *,
        description: str | None | Unset = UNSET,
        fee_structure: ProductFeeStructure
        | ProductFeeStructureParam
        | None
        | Unset = UNSET,
        name: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Product:
        """Update a product

        Partially update product fields. A `fee_structure` is ignored: the charges using the product
        own how it is billed.

        :param fee_structure: Ignored: the charges using the product own how it is billed."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v1/products/{product_id}",
                path_params={
                    "product_id": product_id,
                },
                json_body=to_json_value(
                    UpdateProductRequest(
                        description=description,
                        fee_structure=fee_structure,
                        name=name,
                    ),
                    UpdateProductRequest,
                ),
                error_types={
                    "default": _models.RestErrorResponse,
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
        product_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Archive a product"""
        await self._request(
            ApiRequest(
                method="post",
                path="/api/v1/products/{product_id}/archive",
                path_params={
                    "product_id": product_id,
                },
                error_types={
                    "default": _models.RestErrorResponse,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )

    async def unarchive(
        self,
        product_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Unarchive a product"""
        await self._request(
            ApiRequest(
                method="post",
                path="/api/v1/products/{product_id}/unarchive",
                path_params={
                    "product_id": product_id,
                },
                error_types={
                    "default": _models.RestErrorResponse,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )


class AsyncProductsWithRawResponse:
    """The methods of :class:`AsyncProducts`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncProducts) -> None:
        self._resource = resource
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.archive = async_to_raw_response_wrapper(resource.archive)
        self.unarchive = async_to_raw_response_wrapper(resource.unarchive)

    @property
    def entitlements(self) -> AsyncProductsEntitlementsWithRawResponse:
        """The entitlements API."""
        return AsyncProductsEntitlementsWithRawResponse(self._resource.entitlements)


class Products(ApiBaseSync):
    """Products API."""

    @property
    def with_raw_response(self) -> ProductsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return ProductsWithRawResponse(self)

    @functools.cached_property
    def entitlements(self) -> ProductsEntitlements:
        """The entitlements API."""
        return ProductsEntitlements(self._cfg, self._httpx_client)

    def list(
        self,
        *,
        product_family_id: ProductFamilyId | None = None,
        search: str | None = None,
        order_by: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ProductsListPage:
        """List products

        :param order_by: Sort order. Format: `column.direction`. Allowed columns: `name`, `created_at`. Direction: `asc` or `desc`. Default: `name.asc`.
        :param page: Page number (0-indexed)
        :param per_page: Number of items per page"""

        def fetch(page_param: int | None) -> ProductListResponse:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v1/products",
                    query_params=serialize_query_params(
                        {
                            "product_family_id": product_family_id,
                            "search": search,
                            "order_by": order_by,
                            "page": page_param,
                            "per_page": per_page,
                        },
                    ),
                    error_types={
                        "default": _models.RestErrorResponse,
                    },
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    max_retries=max_retries,
                )
            )
            return decode_response(response, ProductListResponse)

        paging = PagePaging[ProductListResponse, Product](
            items=lambda body: body.data,
            total_pages=lambda body: step(
                body.pagination_meta, lambda v: v.total_pages
            ),
            first_page=0,
        )
        return ProductsListPage._first(fetch, page, paging)

    def create(
        self,
        *,
        name: str,
        product_family_id: ProductFamilyId,
        catalog: bool | None = None,
        description: str | None | Unset = UNSET,
        fee_structure: ProductFeeStructure | ProductFeeStructureParam | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Product:
        """Create a product

        :param fee_structure: Kept and shown back while the product's charges don't bill it one way; billing reads the charges' own structure."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v1/products",
                json_body=to_json_value(
                    CreateProductRequest(
                        catalog=catalog,
                        description=description,
                        fee_structure=fee_structure,
                        name=name,
                        product_family_id=product_family_id,
                    ),
                    CreateProductRequest,
                ),
                error_types={
                    "default": _models.RestErrorResponse,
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
        product_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Product:
        """Get product details"""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v1/products/{product_id}",
                path_params={
                    "product_id": product_id,
                },
                error_types={
                    "default": _models.RestErrorResponse,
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
        product_id: str,
        *,
        description: str | None | Unset = UNSET,
        fee_structure: ProductFeeStructure
        | ProductFeeStructureParam
        | None
        | Unset = UNSET,
        name: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Product:
        """Update a product

        Partially update product fields. A `fee_structure` is ignored: the charges using the product
        own how it is billed.

        :param fee_structure: Ignored: the charges using the product own how it is billed."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v1/products/{product_id}",
                path_params={
                    "product_id": product_id,
                },
                json_body=to_json_value(
                    UpdateProductRequest(
                        description=description,
                        fee_structure=fee_structure,
                        name=name,
                    ),
                    UpdateProductRequest,
                ),
                error_types={
                    "default": _models.RestErrorResponse,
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
        product_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Archive a product"""
        self._request(
            ApiRequest(
                method="post",
                path="/api/v1/products/{product_id}/archive",
                path_params={
                    "product_id": product_id,
                },
                error_types={
                    "default": _models.RestErrorResponse,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )

    def unarchive(
        self,
        product_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Unarchive a product"""
        self._request(
            ApiRequest(
                method="post",
                path="/api/v1/products/{product_id}/unarchive",
                path_params={
                    "product_id": product_id,
                },
                error_types={
                    "default": _models.RestErrorResponse,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )


class ProductsWithRawResponse:
    """The methods of :class:`Products`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Products) -> None:
        self._resource = resource
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.archive = to_raw_response_wrapper(resource.archive)
        self.unarchive = to_raw_response_wrapper(resource.unarchive)

    @property
    def entitlements(self) -> ProductsEntitlementsWithRawResponse:
        """The entitlements API."""
        return ProductsEntitlementsWithRawResponse(self._resource.entitlements)
