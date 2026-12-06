# this file is @generated
"""Subscriptions quantities API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    ChangePreview,
    ChangeQuantity,
    ChangeResult,
    SeatActivation,
    SeatActivationLiteral,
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


class AsyncSubscriptionsQuantities(ApiBaseAsync):
    """Subscriptions quantities API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncSubscriptionsQuantitiesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncSubscriptionsQuantitiesWithRawResponse(self)

    async def update(
        self,
        id_or_external_id: str,
        quantity: str,
        *,
        idempotency_key: str,
        activation: SeatActivation | SeatActivationLiteral | None = None,
        delta: str | None | Unset = UNSET,
        set: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangeResult:
        """Change a seat count

        Sets (`set`) or changes (`delta`) the count, per the quantity's policies: an immediate
        increase is prorated and invoiced; a decrease waits for the period's end unless the quantity
        gives unused time back. With `activation: on_payment`, an increase applies once its invoice
        is paid: the answer is `pending_payment`, the invoice in `awaiting_payment`.

        :param activation: When an increase is in force: `immediate` (the default) or `on_payment` of its invoice. A decrease follows the quantity's policy either way.
        :param delta: The change of the count: `"+1"`, `"-2"`.
        :param set: The count to hold.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/quantities/{quantity}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "quantity": quantity,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    ChangeQuantity(
                        activation=activation,
                        delta=delta,
                        set=set,
                    ),
                    ChangeQuantity,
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
        quantity: str,
        *,
        activation: SeatActivation | SeatActivationLiteral | None = None,
        delta: str | None | Unset = UNSET,
        set: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangePreview:
        """Preview a seat change

        What a `set` or `delta` of the count would bill, nothing written: the prorated invoice of an
        immediate increase, and the subscription after, with its new count and MRR. The count is
        checked against the charge's bounds. With `activation: on_payment`, the invoice is the one
        the increase waits on.

        :param activation: When an increase is in force: `immediate` (the default) or `on_payment` of its invoice. A decrease follows the quantity's policy either way.
        :param delta: The change of the count: `"+1"`, `"-2"`.
        :param set: The count to hold."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/quantities/{quantity}/preview",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "quantity": quantity,
                },
                json_body=to_json_value(
                    ChangeQuantity(
                        activation=activation,
                        delta=delta,
                        set=set,
                    ),
                    ChangeQuantity,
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


class AsyncSubscriptionsQuantitiesWithRawResponse:
    """The methods of :class:`AsyncSubscriptionsQuantities`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncSubscriptionsQuantities) -> None:
        self.update = async_to_raw_response_wrapper(resource.update)
        self.preview = async_to_raw_response_wrapper(resource.preview)


class SubscriptionsQuantities(ApiBaseSync):
    """Subscriptions quantities API."""

    @property
    def with_raw_response(self) -> SubscriptionsQuantitiesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return SubscriptionsQuantitiesWithRawResponse(self)

    def update(
        self,
        id_or_external_id: str,
        quantity: str,
        *,
        idempotency_key: str,
        activation: SeatActivation | SeatActivationLiteral | None = None,
        delta: str | None | Unset = UNSET,
        set: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangeResult:
        """Change a seat count

        Sets (`set`) or changes (`delta`) the count, per the quantity's policies: an immediate
        increase is prorated and invoiced; a decrease waits for the period's end unless the quantity
        gives unused time back. With `activation: on_payment`, an increase applies once its invoice
        is paid: the answer is `pending_payment`, the invoice in `awaiting_payment`.

        :param activation: When an increase is in force: `immediate` (the default) or `on_payment` of its invoice. A decrease follows the quantity's policy either way.
        :param delta: The change of the count: `"+1"`, `"-2"`.
        :param set: The count to hold.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/quantities/{quantity}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "quantity": quantity,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    ChangeQuantity(
                        activation=activation,
                        delta=delta,
                        set=set,
                    ),
                    ChangeQuantity,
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
        quantity: str,
        *,
        activation: SeatActivation | SeatActivationLiteral | None = None,
        delta: str | None | Unset = UNSET,
        set: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangePreview:
        """Preview a seat change

        What a `set` or `delta` of the count would bill, nothing written: the prorated invoice of an
        immediate increase, and the subscription after, with its new count and MRR. The count is
        checked against the charge's bounds. With `activation: on_payment`, the invoice is the one
        the increase waits on.

        :param activation: When an increase is in force: `immediate` (the default) or `on_payment` of its invoice. A decrease follows the quantity's policy either way.
        :param delta: The change of the count: `"+1"`, `"-2"`.
        :param set: The count to hold."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/quantities/{quantity}/preview",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "quantity": quantity,
                },
                json_body=to_json_value(
                    ChangeQuantity(
                        activation=activation,
                        delta=delta,
                        set=set,
                    ),
                    ChangeQuantity,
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


class SubscriptionsQuantitiesWithRawResponse:
    """The methods of :class:`SubscriptionsQuantities`, returning an :class:`APIResponse`."""

    def __init__(self, resource: SubscriptionsQuantities) -> None:
        self.update = to_raw_response_wrapper(resource.update)
        self.preview = to_raw_response_wrapper(resource.preview)
