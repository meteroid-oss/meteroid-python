# this file is @generated
"""Customers payment methods API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    Order,
    OrderLiteral,
    PaymentMethod,
    PaymentMethodList,
)
from ..serialization import UNSET, Unset
from ._pages import (
    AsyncCustomersPaymentMethodsListPage,
    CustomersPaymentMethodsListPage,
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


class AsyncCustomersPaymentMethods(ApiBaseAsync):
    """Customers payment methods API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncCustomersPaymentMethodsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncCustomersPaymentMethodsWithRawResponse(self)

    def list(
        self,
        id_or_external_id: str,
        *,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[PaymentMethod, AsyncCustomersPaymentMethodsListPage]:
        """List a customer's payment methods

        The instruments the customer saved and has not removed, newest first unless `order=asc`,
        paged by cursor. A customer adds one through checkout or the portal.

        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first. Send the same one with each page's cursor."""

        async def fetch(page_param: str | None) -> PaymentMethodList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/customers/{id_or_external_id}/payment-methods",
                    path_params={
                        "id_or_external_id": id_or_external_id,
                    },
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
            return decode_response(response, PaymentMethodList)

        paging = CursorPaging[PaymentMethodList, PaymentMethod](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncCustomersPaymentMethodsListPage._first(fetch, after, paging)
        )

    async def retrieve(
        self,
        id_or_external_id: str,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> PaymentMethod:
        """Get a customer's payment method"""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/payment-methods/{id}",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        return decode_response(response, PaymentMethod)

    async def delete(
        self,
        id_or_external_id: str,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Remove a customer's payment method

        Detaches it at the payment provider, which can no longer charge it. When it was the default,
        the customer's newest usable method becomes the default. A subscription it paid falls back to
        the customer's other methods, or to dunning when none is left. Removing it again is a no-op."""
        await self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/customers/{id_or_external_id}/payment-methods/{id}",
                path_params={
                    "id_or_external_id": id_or_external_id,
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


class AsyncCustomersPaymentMethodsWithRawResponse:
    """The methods of :class:`AsyncCustomersPaymentMethods`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncCustomersPaymentMethods) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.delete = async_to_raw_response_wrapper(resource.delete)


class CustomersPaymentMethods(ApiBaseSync):
    """Customers payment methods API."""

    @property
    def with_raw_response(self) -> CustomersPaymentMethodsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return CustomersPaymentMethodsWithRawResponse(self)

    def list(
        self,
        id_or_external_id: str,
        *,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CustomersPaymentMethodsListPage:
        """List a customer's payment methods

        The instruments the customer saved and has not removed, newest first unless `order=asc`,
        paged by cursor. A customer adds one through checkout or the portal.

        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first. Send the same one with each page's cursor."""

        def fetch(page_param: str | None) -> PaymentMethodList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/customers/{id_or_external_id}/payment-methods",
                    path_params={
                        "id_or_external_id": id_or_external_id,
                    },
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
            return decode_response(response, PaymentMethodList)

        paging = CursorPaging[PaymentMethodList, PaymentMethod](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return CustomersPaymentMethodsListPage._first(fetch, after, paging)

    def retrieve(
        self,
        id_or_external_id: str,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> PaymentMethod:
        """Get a customer's payment method"""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/payment-methods/{id}",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        return decode_response(response, PaymentMethod)

    def delete(
        self,
        id_or_external_id: str,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Remove a customer's payment method

        Detaches it at the payment provider, which can no longer charge it. When it was the default,
        the customer's newest usable method becomes the default. A subscription it paid falls back to
        the customer's other methods, or to dunning when none is left. Removing it again is a no-op."""
        self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/customers/{id_or_external_id}/payment-methods/{id}",
                path_params={
                    "id_or_external_id": id_or_external_id,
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


class CustomersPaymentMethodsWithRawResponse:
    """The methods of :class:`CustomersPaymentMethods`, returning an :class:`APIResponse`."""

    def __init__(self, resource: CustomersPaymentMethods) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.delete = to_raw_response_wrapper(resource.delete)
