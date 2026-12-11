# this file is @generated
"""Credit units API."""

from __future__ import annotations

import typing as t
from decimal import Decimal

from .. import models as _models
from ..models import (
    CreateCreditUnit,
    CreditUnit,
    CreditUnitList,
    Order,
    OrderLiteral,
    UpdateCreditUnit,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncCreditUnitsListPage,
    CreditUnitsListPage,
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


class AsyncCreditUnits(ApiBaseAsync):
    """Credit units API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncCreditUnitsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncCreditUnitsWithRawResponse(self)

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
    ) -> AsyncPaginator[CreditUnit, AsyncCreditUnitsListPage]:
        """List credit units

        Plan feature.

        The tenant's credit units with their prices, newest first unless `order=asc`, paged by cursor;
        archived ones only with `include_archived`.

        :param include_archived: Archived units too.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> CreditUnitList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/credit-units",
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
            return decode_response(response, CreditUnitList)

        paging = CursorPaging[CreditUnitList, CreditUnit](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncCreditUnitsListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        *,
        code: str,
        name: str,
        plural_name: str,
        precision: int,
        prices: dict[str, Decimal] | None = None,
        product: str | None | Unset = UNSET,
        symbol: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CreditUnit:
        """Create a credit unit

        Plan feature.

        Price usage in it with a charge's `credit_unit`, grant it with a credit pack, and sell it
        once it has a `product` and a price. The unit is created with its product and prices at
        once: a refused price creates nothing.

        :param code: 4 to 64 characters A-Z, 0-9 or `_`, starting with a letter (upper-cased); immutable.
        :param name: What one unit is called ("Credit"), at most 64 characters.
        :param plural_name: What several units are called ("Credits"), at most 64 characters.
        :param precision: Decimal places of an amount in the unit, 0 to 6; immutable.
        :param prices: The price of one unit per currency (`{"EUR": "0.01"}`).
        :param product: The product its sales are booked under, by code or id; without one, top-ups of the unit are refused until it is set.
        :param symbol: Printed beside amounts in the unit, at most 8 characters; blank reads as none.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/credit-units",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateCreditUnit(
                        code=code,
                        name=name,
                        plural_name=plural_name,
                        precision=precision,
                        prices=prices,
                        product=product,
                        symbol=symbol,
                    ),
                    CreateCreditUnit,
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
        return decode_response(response, CreditUnit)

    async def retrieve(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CreditUnit:
        """Get a credit unit

        Plan feature.

        By id, or by code (matched upper-cased), with its price in each currency it is sold in."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/credit-units/{id_or_code}",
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
        return decode_response(response, CreditUnit)

    async def update(
        self,
        id_or_code: str,
        *,
        name: str | None | Unset = UNSET,
        plural_name: str | None | Unset = UNSET,
        prices: dict[str, Decimal | None] | None | Unset = UNSET,
        product: str | None | Unset = UNSET,
        symbol: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CreditUnit:
        """Update a credit unit

        Plan feature.

        A JSON merge patch; the code and the precision never change.

        :param prices: The prices to set, by currency; `null` archives a currency's price.
        :param product: The product its sales are booked under, by code or id; `null`: the unit is no longer sold."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/credit-units/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateCreditUnit(
                        name=name,
                        plural_name=plural_name,
                        prices=prices,
                        product=product,
                        symbol=symbol,
                    ),
                    UpdateCreditUnit,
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
        return decode_response(response, CreditUnit)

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
    ) -> CreditUnit:
        """Archive a credit unit

        Plan feature.

        No new price, pack or grant may use it; prices, packs and wallets in it keep working.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/credit-units/{id_or_code}/archive",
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
        return decode_response(response, CreditUnit)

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
    ) -> CreditUnit:
        """Unarchive a credit unit

        Plan feature.

        New prices, packs and grants may use it again. Refused (`403`) when credit pricing is not in
        the organization's plan.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/credit-units/{id_or_code}/unarchive",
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
        return decode_response(response, CreditUnit)


class AsyncCreditUnitsWithRawResponse:
    """The methods of :class:`AsyncCreditUnits`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncCreditUnits) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.archive = async_to_raw_response_wrapper(resource.archive)
        self.unarchive = async_to_raw_response_wrapper(resource.unarchive)


class CreditUnits(ApiBaseSync):
    """Credit units API."""

    @property
    def with_raw_response(self) -> CreditUnitsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return CreditUnitsWithRawResponse(self)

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
    ) -> CreditUnitsListPage:
        """List credit units

        Plan feature.

        The tenant's credit units with their prices, newest first unless `order=asc`, paged by cursor;
        archived ones only with `include_archived`.

        :param include_archived: Archived units too.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> CreditUnitList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/credit-units",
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
            return decode_response(response, CreditUnitList)

        paging = CursorPaging[CreditUnitList, CreditUnit](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return CreditUnitsListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        code: str,
        name: str,
        plural_name: str,
        precision: int,
        prices: dict[str, Decimal] | None = None,
        product: str | None | Unset = UNSET,
        symbol: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CreditUnit:
        """Create a credit unit

        Plan feature.

        Price usage in it with a charge's `credit_unit`, grant it with a credit pack, and sell it
        once it has a `product` and a price. The unit is created with its product and prices at
        once: a refused price creates nothing.

        :param code: 4 to 64 characters A-Z, 0-9 or `_`, starting with a letter (upper-cased); immutable.
        :param name: What one unit is called ("Credit"), at most 64 characters.
        :param plural_name: What several units are called ("Credits"), at most 64 characters.
        :param precision: Decimal places of an amount in the unit, 0 to 6; immutable.
        :param prices: The price of one unit per currency (`{"EUR": "0.01"}`).
        :param product: The product its sales are booked under, by code or id; without one, top-ups of the unit are refused until it is set.
        :param symbol: Printed beside amounts in the unit, at most 8 characters; blank reads as none.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/credit-units",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateCreditUnit(
                        code=code,
                        name=name,
                        plural_name=plural_name,
                        precision=precision,
                        prices=prices,
                        product=product,
                        symbol=symbol,
                    ),
                    CreateCreditUnit,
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
        return decode_response(response, CreditUnit)

    def retrieve(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CreditUnit:
        """Get a credit unit

        Plan feature.

        By id, or by code (matched upper-cased), with its price in each currency it is sold in."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/credit-units/{id_or_code}",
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
        return decode_response(response, CreditUnit)

    def update(
        self,
        id_or_code: str,
        *,
        name: str | None | Unset = UNSET,
        plural_name: str | None | Unset = UNSET,
        prices: dict[str, Decimal | None] | None | Unset = UNSET,
        product: str | None | Unset = UNSET,
        symbol: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CreditUnit:
        """Update a credit unit

        Plan feature.

        A JSON merge patch; the code and the precision never change.

        :param prices: The prices to set, by currency; `null` archives a currency's price.
        :param product: The product its sales are booked under, by code or id; `null`: the unit is no longer sold."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/credit-units/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateCreditUnit(
                        name=name,
                        plural_name=plural_name,
                        prices=prices,
                        product=product,
                        symbol=symbol,
                    ),
                    UpdateCreditUnit,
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
        return decode_response(response, CreditUnit)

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
    ) -> CreditUnit:
        """Archive a credit unit

        Plan feature.

        No new price, pack or grant may use it; prices, packs and wallets in it keep working.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/credit-units/{id_or_code}/archive",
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
        return decode_response(response, CreditUnit)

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
    ) -> CreditUnit:
        """Unarchive a credit unit

        Plan feature.

        New prices, packs and grants may use it again. Refused (`403`) when credit pricing is not in
        the organization's plan.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/credit-units/{id_or_code}/unarchive",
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
        return decode_response(response, CreditUnit)


class CreditUnitsWithRawResponse:
    """The methods of :class:`CreditUnits`, returning an :class:`APIResponse`."""

    def __init__(self, resource: CreditUnits) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.archive = to_raw_response_wrapper(resource.archive)
        self.unarchive = to_raw_response_wrapper(resource.unarchive)
