# this file is @generated
"""Invoices payments API."""

from __future__ import annotations

import typing as t
from datetime import datetime

from .. import models as _models
from ..models import (
    Invoice,
    RecordPayment,
    ReversalKind,
    ReversalKindLiteral,
    ReversePayment,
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


class AsyncInvoicesPayments(ApiBaseAsync):
    """Invoices payments API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncInvoicesPaymentsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncInvoicesPaymentsWithRawResponse(self)

    async def create(
        self,
        id: str,
        *,
        amount: int,
        idempotency_key: str,
        paid_at: datetime | None | Unset = UNSET,
        reference: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Record a payment

        Records a payment received outside Meteroid, in part or in whole: paying what is due makes
        the invoice paid. A written-off invoice takes it too: it is `finalized` again, collected as
        before it was written off. An `Idempotency-Key` is required: a retry never records it twice.

        :param amount: In minor units of the invoice's currency, at most what is due.
        :param paid_at: When it was received, at most a day ahead; now when left out.
        :param reference: The transfer's reference.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/invoices/{id}/payments",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    RecordPayment(
                        amount=amount,
                        paid_at=paid_at,
                        reference=reference,
                    ),
                    RecordPayment,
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
        return decode_response(response, Invoice)

    async def reverse(
        self,
        id: str,
        payment_id: str,
        *,
        kind: ReversalKind | ReversalKindLiteral | str,
        idempotency_key: str,
        reason: str | None | Unset = UNSET,
        reversed_at: datetime | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Reverse a payment

        Records that a payment recorded by hand was clawed back in whole (returned, charged back…).
        An `Idempotency-Key` is required.

        :param kind: Why it was clawed back.
        :param reason: A free-text reason, kept as the payment's `reversal_reason`.
        :param reversed_at: When it was clawed back, at most a day ahead; now when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/invoices/{id}/payments/{payment_id}/reverse",
                path_params={
                    "id": id,
                    "payment_id": payment_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    ReversePayment(
                        kind=kind,
                        reason=reason,
                        reversed_at=reversed_at,
                    ),
                    ReversePayment,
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
        return decode_response(response, Invoice)


class AsyncInvoicesPaymentsWithRawResponse:
    """The methods of :class:`AsyncInvoicesPayments`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncInvoicesPayments) -> None:
        self.create = async_to_raw_response_wrapper(resource.create)
        self.reverse = async_to_raw_response_wrapper(resource.reverse)


class InvoicesPayments(ApiBaseSync):
    """Invoices payments API."""

    @property
    def with_raw_response(self) -> InvoicesPaymentsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return InvoicesPaymentsWithRawResponse(self)

    def create(
        self,
        id: str,
        *,
        amount: int,
        idempotency_key: str,
        paid_at: datetime | None | Unset = UNSET,
        reference: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Record a payment

        Records a payment received outside Meteroid, in part or in whole: paying what is due makes
        the invoice paid. A written-off invoice takes it too: it is `finalized` again, collected as
        before it was written off. An `Idempotency-Key` is required: a retry never records it twice.

        :param amount: In minor units of the invoice's currency, at most what is due.
        :param paid_at: When it was received, at most a day ahead; now when left out.
        :param reference: The transfer's reference.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/invoices/{id}/payments",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    RecordPayment(
                        amount=amount,
                        paid_at=paid_at,
                        reference=reference,
                    ),
                    RecordPayment,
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
        return decode_response(response, Invoice)

    def reverse(
        self,
        id: str,
        payment_id: str,
        *,
        kind: ReversalKind | ReversalKindLiteral | str,
        idempotency_key: str,
        reason: str | None | Unset = UNSET,
        reversed_at: datetime | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Reverse a payment

        Records that a payment recorded by hand was clawed back in whole (returned, charged back…).
        An `Idempotency-Key` is required.

        :param kind: Why it was clawed back.
        :param reason: A free-text reason, kept as the payment's `reversal_reason`.
        :param reversed_at: When it was clawed back, at most a day ahead; now when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/invoices/{id}/payments/{payment_id}/reverse",
                path_params={
                    "id": id,
                    "payment_id": payment_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    ReversePayment(
                        kind=kind,
                        reason=reason,
                        reversed_at=reversed_at,
                    ),
                    ReversePayment,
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
        return decode_response(response, Invoice)


class InvoicesPaymentsWithRawResponse:
    """The methods of :class:`InvoicesPayments`, returning an :class:`APIResponse`."""

    def __init__(self, resource: InvoicesPayments) -> None:
        self.create = to_raw_response_wrapper(resource.create)
        self.reverse = to_raw_response_wrapper(resource.reverse)
