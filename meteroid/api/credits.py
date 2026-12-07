# this file is @generated
"""Credits API."""

from __future__ import annotations

import functools
import typing as t
from datetime import datetime
from decimal import Decimal

from .. import models as _models
from ..models import (
    CreateTopUp,
    LedgerEntry,
    LedgerEntryList,
    TopUp,
    TopUpCollection,
    TopUpCollectionLiteral,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncCreditsListLedgerPage,
    CreditsListLedgerPage,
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
from .credits_grants import (
    AsyncCreditsGrants,
    AsyncCreditsGrantsWithRawResponse,
    CreditsGrants,
    CreditsGrantsWithRawResponse,
)
from .credits_wallets import (
    AsyncCreditsWallets,
    AsyncCreditsWalletsWithRawResponse,
    CreditsWallets,
    CreditsWalletsWithRawResponse,
)

if t.TYPE_CHECKING:
    pass


class AsyncCredits(ApiBaseAsync):
    """Credits API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncCreditsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncCreditsWithRawResponse(self)

    @functools.cached_property
    def grants(self) -> AsyncCreditsGrants:
        """The grants API."""
        return AsyncCreditsGrants(self._cfg, self._httpx_client)

    @functools.cached_property
    def wallets(self) -> AsyncCreditsWallets:
        """The wallets API."""
        return AsyncCreditsWallets(self._cfg, self._httpx_client)

    def list_ledger(
        self,
        id_or_external_id: str,
        *,
        currency: str | None = None,
        credit_unit: str | None = None,
        limit: int | None = None,
        after: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[LedgerEntry, AsyncCreditsListLedgerPage]:
        """List a customer's credit ledger

        Every movement of the customer's credit in one currency or credit unit, newest first (by when
        it took effect, then when it was recorded), with the credit on account after it. Paged by
        cursor: a movement recorded meanwhile with an earlier date shows on the page its date puts it
        on, and no page skips or repeats one.

        :param currency: The ledger of this currency (ISO 4217); the customer's by default.
        :param credit_unit: The ledger of this credit unit (its code) instead; excludes `currency`.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`)."""

        async def fetch(page_param: str | None) -> LedgerEntryList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/customers/{id_or_external_id}/credit-ledger",
                    path_params={
                        "id_or_external_id": id_or_external_id,
                    },
                    query_params=serialize_query_params(
                        {
                            "currency": currency,
                            "credit_unit": credit_unit,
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
            return decode_response(response, LedgerEntryList)

        paging = CursorPaging[LedgerEntryList, LedgerEntry](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncCreditsListLedgerPage._first(fetch, after, paging)
        )

    async def create_top_up(
        self,
        id_or_external_id: str,
        *,
        amount: int,
        idempotency_key: str,
        collection: TopUpCollection | TopUpCollectionLiteral | None = None,
        credit_unit: str | None | Unset = UNSET,
        currency: str | None | Unset = UNSET,
        expires_at: datetime | None | Unset = UNSET,
        payment_method: str | None | Unset = UNSET,
        unit_price: Decimal | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> TopUp:
        """Top up a wallet

        Sells credit: `charge` bills a saved payment method now (or answers a `checkout_url` without
        one), `send_invoice` grants it once the invoice is paid. Credit pays usage from when it takes
        effect: usage of a period that ended before it, back-billed later, stays due (back-billed fixed
        fees are paid). An `Idempotency-Key` is required. A credit unit is sold once it has a `product`
        (`PATCH /api/v2/credit-units/{id_or_code}`).

        :param amount: Credit bought, positive: minor units of the currency, sold one for one untaxed (the usage it pays is taxed when invoiced); or minor units of `credit_unit`, sold at its price per credit in the customer's currency, taxed under the unit's product.
        :param collection: How it is paid; `charge` by default.
        :param credit_unit: A credit unit (its code) to buy credit of, instead of a currency.
        :param currency: The customer's currency when left out; `send_invoice` sells only in it.
        :param expires_at: The credit bought lapses then; never when left out.
        :param payment_method: `charge` only, a payment method id; the customer's default when left out. Without one, the answer carries a `checkout_url` where the customer pays.
        :param unit_price: With `credit_unit`: this purchase's price of one credit, a decimal string in major units of the customer's currency; the customer's agreed price, else the list price, by default.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/top-ups",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateTopUp(
                        amount=amount,
                        collection=collection,
                        credit_unit=credit_unit,
                        currency=currency,
                        expires_at=expires_at,
                        payment_method=payment_method,
                        unit_price=unit_price,
                    ),
                    CreateTopUp,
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
        return decode_response(response, TopUp)


class AsyncCreditsWithRawResponse:
    """The methods of :class:`AsyncCredits`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncCredits) -> None:
        self._resource = resource
        self.list_ledger = async_to_raw_response_wrapper(resource.list_ledger)
        self.create_top_up = async_to_raw_response_wrapper(resource.create_top_up)

    @property
    def grants(self) -> AsyncCreditsGrantsWithRawResponse:
        """The grants API."""
        return AsyncCreditsGrantsWithRawResponse(self._resource.grants)

    @property
    def wallets(self) -> AsyncCreditsWalletsWithRawResponse:
        """The wallets API."""
        return AsyncCreditsWalletsWithRawResponse(self._resource.wallets)


class Credits(ApiBaseSync):
    """Credits API."""

    @property
    def with_raw_response(self) -> CreditsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return CreditsWithRawResponse(self)

    @functools.cached_property
    def grants(self) -> CreditsGrants:
        """The grants API."""
        return CreditsGrants(self._cfg, self._httpx_client)

    @functools.cached_property
    def wallets(self) -> CreditsWallets:
        """The wallets API."""
        return CreditsWallets(self._cfg, self._httpx_client)

    def list_ledger(
        self,
        id_or_external_id: str,
        *,
        currency: str | None = None,
        credit_unit: str | None = None,
        limit: int | None = None,
        after: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CreditsListLedgerPage:
        """List a customer's credit ledger

        Every movement of the customer's credit in one currency or credit unit, newest first (by when
        it took effect, then when it was recorded), with the credit on account after it. Paged by
        cursor: a movement recorded meanwhile with an earlier date shows on the page its date puts it
        on, and no page skips or repeats one.

        :param currency: The ledger of this currency (ISO 4217); the customer's by default.
        :param credit_unit: The ledger of this credit unit (its code) instead; excludes `currency`.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`)."""

        def fetch(page_param: str | None) -> LedgerEntryList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/customers/{id_or_external_id}/credit-ledger",
                    path_params={
                        "id_or_external_id": id_or_external_id,
                    },
                    query_params=serialize_query_params(
                        {
                            "currency": currency,
                            "credit_unit": credit_unit,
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
            return decode_response(response, LedgerEntryList)

        paging = CursorPaging[LedgerEntryList, LedgerEntry](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return CreditsListLedgerPage._first(fetch, after, paging)

    def create_top_up(
        self,
        id_or_external_id: str,
        *,
        amount: int,
        idempotency_key: str,
        collection: TopUpCollection | TopUpCollectionLiteral | None = None,
        credit_unit: str | None | Unset = UNSET,
        currency: str | None | Unset = UNSET,
        expires_at: datetime | None | Unset = UNSET,
        payment_method: str | None | Unset = UNSET,
        unit_price: Decimal | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> TopUp:
        """Top up a wallet

        Sells credit: `charge` bills a saved payment method now (or answers a `checkout_url` without
        one), `send_invoice` grants it once the invoice is paid. Credit pays usage from when it takes
        effect: usage of a period that ended before it, back-billed later, stays due (back-billed fixed
        fees are paid). An `Idempotency-Key` is required. A credit unit is sold once it has a `product`
        (`PATCH /api/v2/credit-units/{id_or_code}`).

        :param amount: Credit bought, positive: minor units of the currency, sold one for one untaxed (the usage it pays is taxed when invoiced); or minor units of `credit_unit`, sold at its price per credit in the customer's currency, taxed under the unit's product.
        :param collection: How it is paid; `charge` by default.
        :param credit_unit: A credit unit (its code) to buy credit of, instead of a currency.
        :param currency: The customer's currency when left out; `send_invoice` sells only in it.
        :param expires_at: The credit bought lapses then; never when left out.
        :param payment_method: `charge` only, a payment method id; the customer's default when left out. Without one, the answer carries a `checkout_url` where the customer pays.
        :param unit_price: With `credit_unit`: this purchase's price of one credit, a decimal string in major units of the customer's currency; the customer's agreed price, else the list price, by default.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/top-ups",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateTopUp(
                        amount=amount,
                        collection=collection,
                        credit_unit=credit_unit,
                        currency=currency,
                        expires_at=expires_at,
                        payment_method=payment_method,
                        unit_price=unit_price,
                    ),
                    CreateTopUp,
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
        return decode_response(response, TopUp)


class CreditsWithRawResponse:
    """The methods of :class:`Credits`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Credits) -> None:
        self._resource = resource
        self.list_ledger = to_raw_response_wrapper(resource.list_ledger)
        self.create_top_up = to_raw_response_wrapper(resource.create_top_up)

    @property
    def grants(self) -> CreditsGrantsWithRawResponse:
        """The grants API."""
        return CreditsGrantsWithRawResponse(self._resource.grants)

    @property
    def wallets(self) -> CreditsWalletsWithRawResponse:
        """The wallets API."""
        return CreditsWalletsWithRawResponse(self._resource.wallets)
