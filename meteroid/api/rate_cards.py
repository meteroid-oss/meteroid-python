# this file is @generated
"""Rate cards API."""

from __future__ import annotations

import builtins
import typing as t
from datetime import date
from decimal import Decimal

from .. import models as _models
from ..models import (
    CreateRateCard,
    DenominationInput,
    DenominationInputLiteral,
    Order,
    OrderLiteral,
    RateCard,
    RateCardChange,
    RateCardChangeList,
    RateCardList,
    RateCardSummary,
    RateInput,
    RateRemoval,
    RatesSet,
    SetRates,
    Unmatched,
    UnmatchedLiteral,
    UpdateRateCard,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncRateCardsListChangesPage,
    AsyncRateCardsListPage,
    RateCardsListChangesPage,
    RateCardsListPage,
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
        RateInputParam,
        RateRemovalParam,
    )


class AsyncRateCards(ApiBaseAsync):
    """Rate cards API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncRateCardsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncRateCardsWithRawResponse(self)

    def list(
        self,
        *,
        metric: str | None = None,
        include_archived: bool | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[RateCardSummary, AsyncRateCardsListPage]:
        """List rate cards

        Beta: this operation may change in a minor release.

        The tenant's cards newest first unless `order=asc`, paged by cursor, without their rates (read a
        card for them); archived ones only with `include_archived`.

        :param metric: Only the cards rating this metric, by code or id.
        :param include_archived: Archived cards too.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> RateCardList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/rate-cards",
                    query_params=serialize_query_params(
                        {
                            "metric": metric,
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
            return decode_response(response, RateCardList)

        paging = CursorPaging[RateCardList, RateCardSummary](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncRateCardsListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        *,
        code: str,
        dimensions: builtins.list[str],
        metric: str,
        name: str,
        credit_unit: str | None | Unset = UNSET,
        denomination: DenominationInput | DenominationInputLiteral | None = None,
        on_unmatched: Unmatched | UnmatchedLiteral | str | None = None,
        unit_size: Decimal | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RateCard:
        """Create a rate card

        Beta: this operation may change in a minor release.

        Answers the card created, without rates: set them with `PATCH …/rates`. What it rates (its
        metric, dimensions, denomination, credit unit and unit size) never changes. A taken `code` is
        refused (`409 code_taken`), as is a metric that does not add up.

        :param code: Unique per tenant, immutable.
        :param credit_unit: The credit unit, by id, of a `credit_unit` card.
        :param dimensions: One to four distinct event properties.
        :param metric: The metric rated, by code or id: one that adds up (a sum or a count).
        :param on_unmatched: What usage no key matches does: `hold` (the default) keeps the invoice waiting until it is rated, `ignore` leaves it unbilled.
        :param unit_size: Rates are per this many units; 1 when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/rate-cards",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateRateCard(
                        code=code,
                        credit_unit=credit_unit,
                        denomination=denomination,
                        dimensions=dimensions,
                        metric=metric,
                        name=name,
                        on_unmatched=on_unmatched,
                        unit_size=unit_size,
                    ),
                    CreateRateCard,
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
        return decode_response(response, RateCard)

    async def retrieve(
        self,
        id_or_code: str,
        *,
        at: date | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RateCard:
        """Get a rate card

        Beta: this operation may change in a minor release.

        The card with the rate of each key and currency in force on `at` (today by default), and
        the changes scheduled after it.

        :param at: The day the rates are read on; today when left out."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/rate-cards/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                query_params=serialize_query_params(
                    {
                        "at": at,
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
        return decode_response(response, RateCard)

    async def update(
        self,
        id_or_code: str,
        *,
        name: str | None | Unset = UNSET,
        on_unmatched: Unmatched | UnmatchedLiteral | str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RateCard:
        """Update a rate card

        Beta: this operation may change in a minor release.

        A JSON merge patch of its name and what unmatched usage does. What it rates never changes.

        :param on_unmatched: What usage no key matches does from then on."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/rate-cards/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateRateCard(
                        name=name,
                        on_unmatched=on_unmatched,
                    ),
                    UpdateRateCard,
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
        return decode_response(response, RateCard)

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
    ) -> RateCard:
        """Archive a rate card

        Beta: this operation may change in a minor release.

        Off the catalog for new prices (a plan draft, an add-on or a subscription's own charge
        pricing by it is refused); the prices it rates keep rating, and its rates can still be set.
        Recorded in its changes.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/rate-cards/{id_or_code}/archive",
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
        return decode_response(response, RateCard)

    def list_changes(
        self,
        id_or_code: str,
        *,
        limit: int | None = None,
        after: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[RateCardChange, AsyncRateCardsListChangesPage]:
        """List a rate card's changes

        Beta: this operation may change in a minor release.

        Newest first: its creation, each batch of rates with the rate each key had before, and each
        rename, with who made it. Paged by cursor like every list.

        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`)."""

        async def fetch(page_param: str | None) -> RateCardChangeList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/rate-cards/{id_or_code}/changes",
                    path_params={
                        "id_or_code": id_or_code,
                    },
                    query_params=serialize_query_params(
                        {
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
            return decode_response(response, RateCardChangeList)

        paging = CursorPaging[RateCardChangeList, RateCardChange](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncRateCardsListChangesPage._first(fetch, after, paging)
        )

    async def update_rates(
        self,
        id_or_code: str,
        *,
        effective_from: date | None | Unset = UNSET,
        rates: t.Sequence[RateInput | RateInputParam] | None = None,
        remove: t.Sequence[RateRemoval | RateRemovalParam] | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RatesSet:
        """Set a rate card's rates

        Beta: this operation may change in a minor release.

        Sets or removes the rates of the keys and currencies listed, from `effective_from` (today by
        default); others are untouched. The body lists changes, not a merge patch, though
        `application/merge-patch+json` is accepted too. Earlier days keep their rates. A key's first rate in a currency may start in the past unless another key rated
        its usage since; a change or removal starts today or later.

        :param effective_from: The day the whole batch takes effect; today when left out. Only a key's first rate in a currency may start on a past day.
        :param rates: Rates to set, 5,000 at most.
        :param remove: Keys to remove, 5,000 at most.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/rate-cards/{id_or_code}/rates",
                path_params={
                    "id_or_code": id_or_code,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    SetRates(
                        effective_from=effective_from,
                        rates=rates,
                        remove=remove,
                    ),
                    SetRates,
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
        return decode_response(response, RatesSet)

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
    ) -> RateCard:
        """Unarchive a rate card

        Beta: this operation may change in a minor release.

        Back on the catalog for new prices. Recorded in its changes; unarchiving a live card changes
        nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/rate-cards/{id_or_code}/unarchive",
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
        return decode_response(response, RateCard)


class AsyncRateCardsWithRawResponse:
    """The methods of :class:`AsyncRateCards`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncRateCards) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.archive = async_to_raw_response_wrapper(resource.archive)
        self.list_changes = async_to_raw_response_wrapper(resource.list_changes)
        self.update_rates = async_to_raw_response_wrapper(resource.update_rates)
        self.unarchive = async_to_raw_response_wrapper(resource.unarchive)


class RateCards(ApiBaseSync):
    """Rate cards API."""

    @property
    def with_raw_response(self) -> RateCardsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return RateCardsWithRawResponse(self)

    def list(
        self,
        *,
        metric: str | None = None,
        include_archived: bool | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RateCardsListPage:
        """List rate cards

        Beta: this operation may change in a minor release.

        The tenant's cards newest first unless `order=asc`, paged by cursor, without their rates (read a
        card for them); archived ones only with `include_archived`.

        :param metric: Only the cards rating this metric, by code or id.
        :param include_archived: Archived cards too.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> RateCardList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/rate-cards",
                    query_params=serialize_query_params(
                        {
                            "metric": metric,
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
            return decode_response(response, RateCardList)

        paging = CursorPaging[RateCardList, RateCardSummary](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return RateCardsListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        code: str,
        dimensions: builtins.list[str],
        metric: str,
        name: str,
        credit_unit: str | None | Unset = UNSET,
        denomination: DenominationInput | DenominationInputLiteral | None = None,
        on_unmatched: Unmatched | UnmatchedLiteral | str | None = None,
        unit_size: Decimal | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RateCard:
        """Create a rate card

        Beta: this operation may change in a minor release.

        Answers the card created, without rates: set them with `PATCH …/rates`. What it rates (its
        metric, dimensions, denomination, credit unit and unit size) never changes. A taken `code` is
        refused (`409 code_taken`), as is a metric that does not add up.

        :param code: Unique per tenant, immutable.
        :param credit_unit: The credit unit, by id, of a `credit_unit` card.
        :param dimensions: One to four distinct event properties.
        :param metric: The metric rated, by code or id: one that adds up (a sum or a count).
        :param on_unmatched: What usage no key matches does: `hold` (the default) keeps the invoice waiting until it is rated, `ignore` leaves it unbilled.
        :param unit_size: Rates are per this many units; 1 when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/rate-cards",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateRateCard(
                        code=code,
                        credit_unit=credit_unit,
                        denomination=denomination,
                        dimensions=dimensions,
                        metric=metric,
                        name=name,
                        on_unmatched=on_unmatched,
                        unit_size=unit_size,
                    ),
                    CreateRateCard,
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
        return decode_response(response, RateCard)

    def retrieve(
        self,
        id_or_code: str,
        *,
        at: date | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RateCard:
        """Get a rate card

        Beta: this operation may change in a minor release.

        The card with the rate of each key and currency in force on `at` (today by default), and
        the changes scheduled after it.

        :param at: The day the rates are read on; today when left out."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/rate-cards/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                query_params=serialize_query_params(
                    {
                        "at": at,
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
        return decode_response(response, RateCard)

    def update(
        self,
        id_or_code: str,
        *,
        name: str | None | Unset = UNSET,
        on_unmatched: Unmatched | UnmatchedLiteral | str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RateCard:
        """Update a rate card

        Beta: this operation may change in a minor release.

        A JSON merge patch of its name and what unmatched usage does. What it rates never changes.

        :param on_unmatched: What usage no key matches does from then on."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/rate-cards/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateRateCard(
                        name=name,
                        on_unmatched=on_unmatched,
                    ),
                    UpdateRateCard,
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
        return decode_response(response, RateCard)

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
    ) -> RateCard:
        """Archive a rate card

        Beta: this operation may change in a minor release.

        Off the catalog for new prices (a plan draft, an add-on or a subscription's own charge
        pricing by it is refused); the prices it rates keep rating, and its rates can still be set.
        Recorded in its changes.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/rate-cards/{id_or_code}/archive",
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
        return decode_response(response, RateCard)

    def list_changes(
        self,
        id_or_code: str,
        *,
        limit: int | None = None,
        after: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RateCardsListChangesPage:
        """List a rate card's changes

        Beta: this operation may change in a minor release.

        Newest first: its creation, each batch of rates with the rate each key had before, and each
        rename, with who made it. Paged by cursor like every list.

        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`)."""

        def fetch(page_param: str | None) -> RateCardChangeList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/rate-cards/{id_or_code}/changes",
                    path_params={
                        "id_or_code": id_or_code,
                    },
                    query_params=serialize_query_params(
                        {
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
            return decode_response(response, RateCardChangeList)

        paging = CursorPaging[RateCardChangeList, RateCardChange](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return RateCardsListChangesPage._first(fetch, after, paging)

    def update_rates(
        self,
        id_or_code: str,
        *,
        effective_from: date | None | Unset = UNSET,
        rates: t.Sequence[RateInput | RateInputParam] | None = None,
        remove: t.Sequence[RateRemoval | RateRemovalParam] | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RatesSet:
        """Set a rate card's rates

        Beta: this operation may change in a minor release.

        Sets or removes the rates of the keys and currencies listed, from `effective_from` (today by
        default); others are untouched. The body lists changes, not a merge patch, though
        `application/merge-patch+json` is accepted too. Earlier days keep their rates. A key's first rate in a currency may start in the past unless another key rated
        its usage since; a change or removal starts today or later.

        :param effective_from: The day the whole batch takes effect; today when left out. Only a key's first rate in a currency may start on a past day.
        :param rates: Rates to set, 5,000 at most.
        :param remove: Keys to remove, 5,000 at most.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/rate-cards/{id_or_code}/rates",
                path_params={
                    "id_or_code": id_or_code,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    SetRates(
                        effective_from=effective_from,
                        rates=rates,
                        remove=remove,
                    ),
                    SetRates,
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
        return decode_response(response, RatesSet)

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
    ) -> RateCard:
        """Unarchive a rate card

        Beta: this operation may change in a minor release.

        Back on the catalog for new prices. Recorded in its changes; unarchiving a live card changes
        nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/rate-cards/{id_or_code}/unarchive",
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
        return decode_response(response, RateCard)


class RateCardsWithRawResponse:
    """The methods of :class:`RateCards`, returning an :class:`APIResponse`."""

    def __init__(self, resource: RateCards) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.archive = to_raw_response_wrapper(resource.archive)
        self.list_changes = to_raw_response_wrapper(resource.list_changes)
        self.update_rates = to_raw_response_wrapper(resource.update_rates)
        self.unarchive = to_raw_response_wrapper(resource.unarchive)
