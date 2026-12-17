# this file is @generated
"""Subscriptions plan change API."""

from __future__ import annotations

import typing as t
from decimal import Decimal

from .. import models as _models
from ..models import (
    ChangeCheckoutInput,
    ChangePlan,
    ChangePreview,
    ChangeResult,
    When,
)
from ..serialization import UNSET, Unset, to_json_value
from ._response import async_to_raw_response_wrapper, to_raw_response_wrapper
from .common import (
    ApiBaseAsync,
    ApiBaseSync,
    ApiRequest,
    Timeout,
    decode_response,
    header_value,
)

if t.TYPE_CHECKING:
    from ..models import (
        ChangeCheckoutInputParam,
        WhenParam,
    )


class AsyncSubscriptionsPlanChange(ApiBaseAsync):
    """Subscriptions plan change API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncSubscriptionsPlanChangeWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncSubscriptionsPlanChangeWithRawResponse(self)

    async def create(
        self,
        id_or_external_id: str,
        *,
        plan: str,
        idempotency_key: str,
        checkout: ChangeCheckoutInput | ChangeCheckoutInputParam | None | Unset = UNSET,
        levels: dict[str, Decimal] | None = None,
        option: str | None | Unset = UNSET,
        prices: dict[str, Decimal] | None = None,
        quantities: dict[str, Decimal] | None = None,
        version: int | None | Unset = UNSET,
        when: When | WhenParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangeResult:
        """Change the plan

        Moves the subscription to another plan, option or version. Seat counts and levels on the new
        plan default to those held. An `Idempotency-Key` is required. Which `when` each direction takes:

        - `upgrade` or `lateral`: `immediate` (prorated) or `period_end`.
        - `downgrade` (any fixed fee, credit pack or billing period lower or dropped, or a plan billing
          nothing): `period_end` only; `immediate` answers 422 `when_refused`. From a plan billing
          nothing to one that bills is always an `upgrade`.
        - Under a minimum commitment, any direction: `period_end` only.
        - On a given date: a phase from that date (`POST …/timeline`, Enterprise), not a `when`.

        The preview answers the `direction` before the change is sent.

        With `checkout`, an immediate upgrade the customer can pay online is sold at a checkout: the
        answer is `checkout_required` with the checkout's `url`, and the change is made once paid.

        :param checkout: Sold at a checkout: when the change is an immediate upgrade and the customer can pay online, it is not made yet; the answer is `checkout_required` with the `checkout` to send the customer to, and the change is made once it is paid. Otherwise the change is made as without it. Not with `prices`: a checkout sells the plan's own prices.
        :param levels: Levels on the new plan, by product code; the level held when the new plan sells it.
        :param option: The option's alias. Left out: the subscription's own alias when the new version sells it in the subscription's currency, else the option billing on the same period, else the first sold there. A subscription never changes currency: a version not sold in it is refused.
        :param plan: The plan moved to, by code or id.
        :param prices: Prices on the new plan, by product code: a charge priced by one amount (a rate, a seat, a capacity) at its own price, a decimal in the subscription's currency, over the list price.
        :param quantities: Seat counts on the new plan, by managed quantity code; the counts held when left out.
        :param version: A published version's number; the active one when left out.
        :param when: Required: `immediate` or `period_end`; a downgrade at the period's end only. Left out on a subscription billing nothing (a free plan, no period to wait for): `immediate`.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/plan-change",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    ChangePlan(
                        checkout=checkout,
                        levels=levels,
                        option=option,
                        plan=plan,
                        prices=prices,
                        quantities=quantities,
                        version=version,
                        when=when,
                    ),
                    ChangePlan,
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
        return decode_response(response, ChangeResult)

    async def preview(
        self,
        id_or_external_id: str,
        *,
        plan: str,
        checkout: ChangeCheckoutInput | ChangeCheckoutInputParam | None | Unset = UNSET,
        levels: dict[str, Decimal] | None = None,
        option: str | None | Unset = UNSET,
        prices: dict[str, Decimal] | None = None,
        quantities: dict[str, Decimal] | None = None,
        version: int | None | Unset = UNSET,
        when: When | WhenParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangePreview:
        """Preview a plan change

        What moving to another plan (or option, or version) would bill and leave, nothing written.
        `direction` and `when` read as on `change_plan`: a downgrade is `period_end` only.

        :param checkout: Sold at a checkout: when the change is an immediate upgrade and the customer can pay online, it is not made yet; the answer is `checkout_required` with the `checkout` to send the customer to, and the change is made once it is paid. Otherwise the change is made as without it. Not with `prices`: a checkout sells the plan's own prices.
        :param levels: Levels on the new plan, by product code; the level held when the new plan sells it.
        :param option: The option's alias. Left out: the subscription's own alias when the new version sells it in the subscription's currency, else the option billing on the same period, else the first sold there. A subscription never changes currency: a version not sold in it is refused.
        :param plan: The plan moved to, by code or id.
        :param prices: Prices on the new plan, by product code: a charge priced by one amount (a rate, a seat, a capacity) at its own price, a decimal in the subscription's currency, over the list price.
        :param quantities: Seat counts on the new plan, by managed quantity code; the counts held when left out.
        :param version: A published version's number; the active one when left out.
        :param when: Required: `immediate` or `period_end`; a downgrade at the period's end only. Left out on a subscription billing nothing (a free plan, no period to wait for): `immediate`."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/plan-change/preview",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                json_body=to_json_value(
                    ChangePlan(
                        checkout=checkout,
                        levels=levels,
                        option=option,
                        plan=plan,
                        prices=prices,
                        quantities=quantities,
                        version=version,
                        when=when,
                    ),
                    ChangePlan,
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
        return decode_response(response, ChangePreview)


class AsyncSubscriptionsPlanChangeWithRawResponse:
    """The methods of :class:`AsyncSubscriptionsPlanChange`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncSubscriptionsPlanChange) -> None:
        self.create = async_to_raw_response_wrapper(resource.create)
        self.preview = async_to_raw_response_wrapper(resource.preview)


class SubscriptionsPlanChange(ApiBaseSync):
    """Subscriptions plan change API."""

    @property
    def with_raw_response(self) -> SubscriptionsPlanChangeWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return SubscriptionsPlanChangeWithRawResponse(self)

    def create(
        self,
        id_or_external_id: str,
        *,
        plan: str,
        idempotency_key: str,
        checkout: ChangeCheckoutInput | ChangeCheckoutInputParam | None | Unset = UNSET,
        levels: dict[str, Decimal] | None = None,
        option: str | None | Unset = UNSET,
        prices: dict[str, Decimal] | None = None,
        quantities: dict[str, Decimal] | None = None,
        version: int | None | Unset = UNSET,
        when: When | WhenParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangeResult:
        """Change the plan

        Moves the subscription to another plan, option or version. Seat counts and levels on the new
        plan default to those held. An `Idempotency-Key` is required. Which `when` each direction takes:

        - `upgrade` or `lateral`: `immediate` (prorated) or `period_end`.
        - `downgrade` (any fixed fee, credit pack or billing period lower or dropped, or a plan billing
          nothing): `period_end` only; `immediate` answers 422 `when_refused`. From a plan billing
          nothing to one that bills is always an `upgrade`.
        - Under a minimum commitment, any direction: `period_end` only.
        - On a given date: a phase from that date (`POST …/timeline`, Enterprise), not a `when`.

        The preview answers the `direction` before the change is sent.

        With `checkout`, an immediate upgrade the customer can pay online is sold at a checkout: the
        answer is `checkout_required` with the checkout's `url`, and the change is made once paid.

        :param checkout: Sold at a checkout: when the change is an immediate upgrade and the customer can pay online, it is not made yet; the answer is `checkout_required` with the `checkout` to send the customer to, and the change is made once it is paid. Otherwise the change is made as without it. Not with `prices`: a checkout sells the plan's own prices.
        :param levels: Levels on the new plan, by product code; the level held when the new plan sells it.
        :param option: The option's alias. Left out: the subscription's own alias when the new version sells it in the subscription's currency, else the option billing on the same period, else the first sold there. A subscription never changes currency: a version not sold in it is refused.
        :param plan: The plan moved to, by code or id.
        :param prices: Prices on the new plan, by product code: a charge priced by one amount (a rate, a seat, a capacity) at its own price, a decimal in the subscription's currency, over the list price.
        :param quantities: Seat counts on the new plan, by managed quantity code; the counts held when left out.
        :param version: A published version's number; the active one when left out.
        :param when: Required: `immediate` or `period_end`; a downgrade at the period's end only. Left out on a subscription billing nothing (a free plan, no period to wait for): `immediate`.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/plan-change",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    ChangePlan(
                        checkout=checkout,
                        levels=levels,
                        option=option,
                        plan=plan,
                        prices=prices,
                        quantities=quantities,
                        version=version,
                        when=when,
                    ),
                    ChangePlan,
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
        return decode_response(response, ChangeResult)

    def preview(
        self,
        id_or_external_id: str,
        *,
        plan: str,
        checkout: ChangeCheckoutInput | ChangeCheckoutInputParam | None | Unset = UNSET,
        levels: dict[str, Decimal] | None = None,
        option: str | None | Unset = UNSET,
        prices: dict[str, Decimal] | None = None,
        quantities: dict[str, Decimal] | None = None,
        version: int | None | Unset = UNSET,
        when: When | WhenParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangePreview:
        """Preview a plan change

        What moving to another plan (or option, or version) would bill and leave, nothing written.
        `direction` and `when` read as on `change_plan`: a downgrade is `period_end` only.

        :param checkout: Sold at a checkout: when the change is an immediate upgrade and the customer can pay online, it is not made yet; the answer is `checkout_required` with the `checkout` to send the customer to, and the change is made once it is paid. Otherwise the change is made as without it. Not with `prices`: a checkout sells the plan's own prices.
        :param levels: Levels on the new plan, by product code; the level held when the new plan sells it.
        :param option: The option's alias. Left out: the subscription's own alias when the new version sells it in the subscription's currency, else the option billing on the same period, else the first sold there. A subscription never changes currency: a version not sold in it is refused.
        :param plan: The plan moved to, by code or id.
        :param prices: Prices on the new plan, by product code: a charge priced by one amount (a rate, a seat, a capacity) at its own price, a decimal in the subscription's currency, over the list price.
        :param quantities: Seat counts on the new plan, by managed quantity code; the counts held when left out.
        :param version: A published version's number; the active one when left out.
        :param when: Required: `immediate` or `period_end`; a downgrade at the period's end only. Left out on a subscription billing nothing (a free plan, no period to wait for): `immediate`."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/plan-change/preview",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                json_body=to_json_value(
                    ChangePlan(
                        checkout=checkout,
                        levels=levels,
                        option=option,
                        plan=plan,
                        prices=prices,
                        quantities=quantities,
                        version=version,
                        when=when,
                    ),
                    ChangePlan,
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
        return decode_response(response, ChangePreview)


class SubscriptionsPlanChangeWithRawResponse:
    """The methods of :class:`SubscriptionsPlanChange`, returning an :class:`APIResponse`."""

    def __init__(self, resource: SubscriptionsPlanChange) -> None:
        self.create = to_raw_response_wrapper(resource.create)
        self.preview = to_raw_response_wrapper(resource.preview)
