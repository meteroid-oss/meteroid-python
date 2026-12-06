# this file is @generated
"""Credits grants API."""

from __future__ import annotations

import builtins
import typing as t
from datetime import datetime

from .. import models as _models
from ..models import (
    AppliesTo,
    AppliesToLiteral,
    CostInput,
    CreateCreditGrant,
    CustomerCreditGrant,
    CustomerCreditGrantList,
    GrantStatus,
    GrantType,
    GrantTypeLiteral,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncCreditsGrantsListPage,
    CreditsGrantsListPage,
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
        CostInputParam,
    )


class AsyncCreditsGrants(ApiBaseAsync):
    """Credits grants API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncCreditsGrantsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncCreditsGrantsWithRawResponse(self)

    def list(
        self,
        id_or_external_id: str,
        *,
        currency: str | None = None,
        credit_unit: str | None = None,
        status: builtins.list[GrantStatus] | None = None,
        subscription: str | None = None,
        limit: int | None = None,
        after: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[CustomerCreditGrant, AsyncCreditsGrantsListPage]:
        """List a customer's credit grants

        Newest first, in every currency and credit unit unless filtered. Paged by cursor: a grant
        recorded meanwhile is on the first page, and shifts none of the others.

        :param currency: Only the grants in this currency (ISO 4217).
        :param credit_unit: Only the grants in this credit unit (its code); excludes `currency`.
        :param status: Only the grants in one of these statuses: repeat the parameter for several (`?status=pending&status=active`).
        :param subscription: Only the grants that belong to this subscription, by id or external id.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`)."""

        async def fetch(page_param: str | None) -> CustomerCreditGrantList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/customers/{id_or_external_id}/credit-grants",
                    path_params={
                        "id_or_external_id": id_or_external_id,
                    },
                    query_params=serialize_query_params(
                        {
                            "currency": currency,
                            "credit_unit": credit_unit,
                            "status": status,
                            "subscription": subscription,
                            "limit": limit,
                            "after": page_param,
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
            return decode_response(response, CustomerCreditGrantList)

        paging = CursorPaging[CustomerCreditGrantList, CustomerCreditGrant](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncCreditsGrantsListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        id_or_external_id: str,
        *,
        amount: int,
        type: GrantType | GrantTypeLiteral | str,
        idempotency_key: str,
        applies_to: AppliesTo | AppliesToLiteral | str | None = None,
        cost: CostInput | CostInputParam | None | Unset = UNSET,
        credit_unit: str | None | Unset = UNSET,
        currency: str | None | Unset = UNSET,
        expires_at: datetime | None | Unset = UNSET,
        priority: int | None | Unset = UNSET,
        products: builtins.list[str] | None | Unset = UNSET,
        reason: str | None | Unset = UNSET,
        reference: str | None | Unset = UNSET,
        subscription: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CustomerCreditGrant:
        """Grant credit

        Credit given (`promotional`), or paid for outside of Meteroid (`paid`), without charging or
        invoicing. Credit pays usage from when it takes effect: usage of a period that ended before it,
        back-billed later, stays due (back-billed fixed fees are paid). An `Idempotency-Key` is
        required.

        :param amount: Positive, in minor units of the currency, or of `credit_unit`.
        :param applies_to: What the credit pays; `all` by default.
        :param cost: Required for paid credit in a credit unit. Paid currency credit costing less than its amount is granted as paid for the cost and promotional for the rest (`bonus_grant`).
        :param credit_unit: A credit unit (its code) instead of a currency; its credit pays any charge.
        :param currency: The customer's currency when left out (and no `credit_unit`).
        :param expires_at: Unspent credit lapses then; never when left out.
        :param priority: 100 by default; lower is drawn first.
        :param products: Only these products' charges, by code or id; every product when left out.
        :param reason: Shown on the credit ledger.
        :param reference: Your own reference; required for paid credit costing more than zero when the customer's invoicing entity is French (the invoice or receipt of its payment).
        :param subscription: The subscription it belongs to, by id or external id: it pays only that subscription's charges, and lapses when it ends.
        :param type: `promotional` gives credit; `paid` records credit the customer paid for outside of Meteroid (nothing is charged nor invoiced). Sell credit with a top-up.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/credit-grants",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateCreditGrant(
                        amount=amount,
                        applies_to=applies_to,
                        cost=cost,
                        credit_unit=credit_unit,
                        currency=currency,
                        expires_at=expires_at,
                        priority=priority,
                        products=products,
                        reason=reason,
                        reference=reference,
                        subscription=subscription,
                        type=type,
                    ),
                    CreateCreditGrant,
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
        return decode_response(response, CustomerCreditGrant)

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
    ) -> CustomerCreditGrant:
        """Get a customer's credit grant

        As the customer's credit grants list it: what is left of it, its state now, what it pays."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/credit-grants/{id}",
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
        return decode_response(response, CustomerCreditGrant)


class AsyncCreditsGrantsWithRawResponse:
    """The methods of :class:`AsyncCreditsGrants`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncCreditsGrants) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)


class CreditsGrants(ApiBaseSync):
    """Credits grants API."""

    @property
    def with_raw_response(self) -> CreditsGrantsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return CreditsGrantsWithRawResponse(self)

    def list(
        self,
        id_or_external_id: str,
        *,
        currency: str | None = None,
        credit_unit: str | None = None,
        status: builtins.list[GrantStatus] | None = None,
        subscription: str | None = None,
        limit: int | None = None,
        after: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CreditsGrantsListPage:
        """List a customer's credit grants

        Newest first, in every currency and credit unit unless filtered. Paged by cursor: a grant
        recorded meanwhile is on the first page, and shifts none of the others.

        :param currency: Only the grants in this currency (ISO 4217).
        :param credit_unit: Only the grants in this credit unit (its code); excludes `currency`.
        :param status: Only the grants in one of these statuses: repeat the parameter for several (`?status=pending&status=active`).
        :param subscription: Only the grants that belong to this subscription, by id or external id.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`)."""

        def fetch(page_param: str | None) -> CustomerCreditGrantList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/customers/{id_or_external_id}/credit-grants",
                    path_params={
                        "id_or_external_id": id_or_external_id,
                    },
                    query_params=serialize_query_params(
                        {
                            "currency": currency,
                            "credit_unit": credit_unit,
                            "status": status,
                            "subscription": subscription,
                            "limit": limit,
                            "after": page_param,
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
            return decode_response(response, CustomerCreditGrantList)

        paging = CursorPaging[CustomerCreditGrantList, CustomerCreditGrant](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return CreditsGrantsListPage._first(fetch, after, paging)

    def create(
        self,
        id_or_external_id: str,
        *,
        amount: int,
        type: GrantType | GrantTypeLiteral | str,
        idempotency_key: str,
        applies_to: AppliesTo | AppliesToLiteral | str | None = None,
        cost: CostInput | CostInputParam | None | Unset = UNSET,
        credit_unit: str | None | Unset = UNSET,
        currency: str | None | Unset = UNSET,
        expires_at: datetime | None | Unset = UNSET,
        priority: int | None | Unset = UNSET,
        products: builtins.list[str] | None | Unset = UNSET,
        reason: str | None | Unset = UNSET,
        reference: str | None | Unset = UNSET,
        subscription: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CustomerCreditGrant:
        """Grant credit

        Credit given (`promotional`), or paid for outside of Meteroid (`paid`), without charging or
        invoicing. Credit pays usage from when it takes effect: usage of a period that ended before it,
        back-billed later, stays due (back-billed fixed fees are paid). An `Idempotency-Key` is
        required.

        :param amount: Positive, in minor units of the currency, or of `credit_unit`.
        :param applies_to: What the credit pays; `all` by default.
        :param cost: Required for paid credit in a credit unit. Paid currency credit costing less than its amount is granted as paid for the cost and promotional for the rest (`bonus_grant`).
        :param credit_unit: A credit unit (its code) instead of a currency; its credit pays any charge.
        :param currency: The customer's currency when left out (and no `credit_unit`).
        :param expires_at: Unspent credit lapses then; never when left out.
        :param priority: 100 by default; lower is drawn first.
        :param products: Only these products' charges, by code or id; every product when left out.
        :param reason: Shown on the credit ledger.
        :param reference: Your own reference; required for paid credit costing more than zero when the customer's invoicing entity is French (the invoice or receipt of its payment).
        :param subscription: The subscription it belongs to, by id or external id: it pays only that subscription's charges, and lapses when it ends.
        :param type: `promotional` gives credit; `paid` records credit the customer paid for outside of Meteroid (nothing is charged nor invoiced). Sell credit with a top-up.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/credit-grants",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateCreditGrant(
                        amount=amount,
                        applies_to=applies_to,
                        cost=cost,
                        credit_unit=credit_unit,
                        currency=currency,
                        expires_at=expires_at,
                        priority=priority,
                        products=products,
                        reason=reason,
                        reference=reference,
                        subscription=subscription,
                        type=type,
                    ),
                    CreateCreditGrant,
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
        return decode_response(response, CustomerCreditGrant)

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
    ) -> CustomerCreditGrant:
        """Get a customer's credit grant

        As the customer's credit grants list it: what is left of it, its state now, what it pays."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/credit-grants/{id}",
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
        return decode_response(response, CustomerCreditGrant)


class CreditsGrantsWithRawResponse:
    """The methods of :class:`CreditsGrants`, returning an :class:`APIResponse`."""

    def __init__(self, resource: CreditsGrants) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
