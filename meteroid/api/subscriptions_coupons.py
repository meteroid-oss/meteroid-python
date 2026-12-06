# this file is @generated
"""Subscriptions coupons API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    RedeemCoupon,
    Subscription,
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
    pass


class AsyncSubscriptionsCoupons(ApiBaseAsync):
    """Subscriptions coupons API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncSubscriptionsCouponsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncSubscriptionsCouponsWithRawResponse(self)

    async def redeem(
        self,
        id_or_external_id: str,
        *,
        coupon: str,
        idempotency_key: str,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """Redeem a coupon on a subscription

        Plan feature.

        Redeems a coupon's code on a running subscription (active or in its trial, no cancellation or
        plan change pending) now, with every check a code takes: its own discount, or the offer it
        gives, from today, discounts from the next period. Counted on the coupon.

        :param coupon: The coupon's id (`cou_…`), else its code.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/coupons",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    RedeemCoupon(
                        coupon=coupon,
                    ),
                    RedeemCoupon,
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
        return decode_response(response, Subscription)

    async def end(
        self,
        id_or_external_id: str,
        coupon: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """End a coupon's redemption on a subscription

        Ends what the code redeemed on the subscription gives, now: its own discount (and its funded
        credit), or every grant of the offer it gave, as ending each grant does. `{coupon}` is the
        coupon's id or its code, as the subscription's `coupons` list it.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/coupons/{coupon}/end",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "coupon": coupon,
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
        return decode_response(response, Subscription)


class AsyncSubscriptionsCouponsWithRawResponse:
    """The methods of :class:`AsyncSubscriptionsCoupons`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncSubscriptionsCoupons) -> None:
        self.redeem = async_to_raw_response_wrapper(resource.redeem)
        self.end = async_to_raw_response_wrapper(resource.end)


class SubscriptionsCoupons(ApiBaseSync):
    """Subscriptions coupons API."""

    @property
    def with_raw_response(self) -> SubscriptionsCouponsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return SubscriptionsCouponsWithRawResponse(self)

    def redeem(
        self,
        id_or_external_id: str,
        *,
        coupon: str,
        idempotency_key: str,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """Redeem a coupon on a subscription

        Plan feature.

        Redeems a coupon's code on a running subscription (active or in its trial, no cancellation or
        plan change pending) now, with every check a code takes: its own discount, or the offer it
        gives, from today, discounts from the next period. Counted on the coupon.

        :param coupon: The coupon's id (`cou_…`), else its code.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/coupons",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    RedeemCoupon(
                        coupon=coupon,
                    ),
                    RedeemCoupon,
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
        return decode_response(response, Subscription)

    def end(
        self,
        id_or_external_id: str,
        coupon: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """End a coupon's redemption on a subscription

        Ends what the code redeemed on the subscription gives, now: its own discount (and its funded
        credit), or every grant of the offer it gave, as ending each grant does. `{coupon}` is the
        coupon's id or its code, as the subscription's `coupons` list it.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/coupons/{coupon}/end",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "coupon": coupon,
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
        return decode_response(response, Subscription)


class SubscriptionsCouponsWithRawResponse:
    """The methods of :class:`SubscriptionsCoupons`, returning an :class:`APIResponse`."""

    def __init__(self, resource: SubscriptionsCoupons) -> None:
        self.redeem = to_raw_response_wrapper(resource.redeem)
        self.end = to_raw_response_wrapper(resource.end)
