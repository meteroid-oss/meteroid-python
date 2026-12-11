# this file is @generated
"""Subscriptions end term early API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    ChangePreview,
    ChangeResult,
    EndTermEarlyInput,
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
        WhenParam,
    )


class AsyncSubscriptionsEndTermEarly(ApiBaseAsync):
    """Subscriptions end term early API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncSubscriptionsEndTermEarlyWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncSubscriptionsEndTermEarlyWithRawResponse(self)

    async def create(
        self,
        id_or_external_id: str,
        *,
        reason: str,
        refund_unused: bool | None = None,
        waive_charges: bool | None = None,
        when: When | WhenParam | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangeResult:
        """End a term early

        Plan feature.

        Cancels the subscription on a date its contract term does not let it end yet, giving the
        reason. A term with an early-termination fee bills it on the final invoice, unless
        `waive_charges`. Refused when the term lets the subscription end then (`422`): cancel it with
        `POST …/cancel`. An `Idempotency-Key` is required.

        :param reason: Why the term ends early, 1 to 500 characters; kept with the cancellation and recorded on the subscription's activity.
        :param refund_unused: Give back the unused time billed in advance for the period it ends in, which an early ending keeps otherwise.
        :param waive_charges: Bill neither the early-termination fee nor the milestones of the payment schedule not billed yet.
        :param when: Required: `immediate`, `period_end` or `date`, as a cancellation's.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/end-term-early",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    EndTermEarlyInput(
                        reason=reason,
                        refund_unused=refund_unused,
                        waive_charges=waive_charges,
                        when=when,
                    ),
                    EndTermEarlyInput,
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
        reason: str,
        refund_unused: bool | None = None,
        waive_charges: bool | None = None,
        when: When | WhenParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangePreview:
        """Preview ending a term early

        Plan feature.

        What `POST …/end-term-early` would issue, as `POST …/cancel/preview` reads a cancellation:
        the final invoice and credit note, and what ending the term early bills (`early_termination`).

        :param reason: Why the term ends early, 1 to 500 characters; kept with the cancellation and recorded on the subscription's activity.
        :param refund_unused: Give back the unused time billed in advance for the period it ends in, which an early ending keeps otherwise.
        :param waive_charges: Bill neither the early-termination fee nor the milestones of the payment schedule not billed yet.
        :param when: Required: `immediate`, `period_end` or `date`, as a cancellation's."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/end-term-early/preview",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                json_body=to_json_value(
                    EndTermEarlyInput(
                        reason=reason,
                        refund_unused=refund_unused,
                        waive_charges=waive_charges,
                        when=when,
                    ),
                    EndTermEarlyInput,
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


class AsyncSubscriptionsEndTermEarlyWithRawResponse:
    """The methods of :class:`AsyncSubscriptionsEndTermEarly`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncSubscriptionsEndTermEarly) -> None:
        self.create = async_to_raw_response_wrapper(resource.create)
        self.preview = async_to_raw_response_wrapper(resource.preview)


class SubscriptionsEndTermEarly(ApiBaseSync):
    """Subscriptions end term early API."""

    @property
    def with_raw_response(self) -> SubscriptionsEndTermEarlyWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return SubscriptionsEndTermEarlyWithRawResponse(self)

    def create(
        self,
        id_or_external_id: str,
        *,
        reason: str,
        refund_unused: bool | None = None,
        waive_charges: bool | None = None,
        when: When | WhenParam | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangeResult:
        """End a term early

        Plan feature.

        Cancels the subscription on a date its contract term does not let it end yet, giving the
        reason. A term with an early-termination fee bills it on the final invoice, unless
        `waive_charges`. Refused when the term lets the subscription end then (`422`): cancel it with
        `POST …/cancel`. An `Idempotency-Key` is required.

        :param reason: Why the term ends early, 1 to 500 characters; kept with the cancellation and recorded on the subscription's activity.
        :param refund_unused: Give back the unused time billed in advance for the period it ends in, which an early ending keeps otherwise.
        :param waive_charges: Bill neither the early-termination fee nor the milestones of the payment schedule not billed yet.
        :param when: Required: `immediate`, `period_end` or `date`, as a cancellation's.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/end-term-early",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    EndTermEarlyInput(
                        reason=reason,
                        refund_unused=refund_unused,
                        waive_charges=waive_charges,
                        when=when,
                    ),
                    EndTermEarlyInput,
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
        reason: str,
        refund_unused: bool | None = None,
        waive_charges: bool | None = None,
        when: When | WhenParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangePreview:
        """Preview ending a term early

        Plan feature.

        What `POST …/end-term-early` would issue, as `POST …/cancel/preview` reads a cancellation:
        the final invoice and credit note, and what ending the term early bills (`early_termination`).

        :param reason: Why the term ends early, 1 to 500 characters; kept with the cancellation and recorded on the subscription's activity.
        :param refund_unused: Give back the unused time billed in advance for the period it ends in, which an early ending keeps otherwise.
        :param waive_charges: Bill neither the early-termination fee nor the milestones of the payment schedule not billed yet.
        :param when: Required: `immediate`, `period_end` or `date`, as a cancellation's."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/end-term-early/preview",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                json_body=to_json_value(
                    EndTermEarlyInput(
                        reason=reason,
                        refund_unused=refund_unused,
                        waive_charges=waive_charges,
                        when=when,
                    ),
                    EndTermEarlyInput,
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


class SubscriptionsEndTermEarlyWithRawResponse:
    """The methods of :class:`SubscriptionsEndTermEarly`, returning an :class:`APIResponse`."""

    def __init__(self, resource: SubscriptionsEndTermEarly) -> None:
        self.create = to_raw_response_wrapper(resource.create)
        self.preview = to_raw_response_wrapper(resource.preview)
