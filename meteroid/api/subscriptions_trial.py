# this file is @generated
"""Subscriptions trial API."""

from __future__ import annotations

import typing as t
from datetime import date

from .. import models as _models
from ..models import (
    ExtendTrial,
    Subscription,
    TrialEndPreview,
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


class AsyncSubscriptionsTrial(ApiBaseAsync):
    """Subscriptions trial API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncSubscriptionsTrialWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncSubscriptionsTrialWithRawResponse(self)

    async def end(
        self,
        id_or_external_id: str,
        *,
        idempotency_key: str,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """End a subscription's trial now

        The trial ends today and its end action applies now: a converting trial starts billing today,
        its opening invoice issued; one cancelling at its end ends the subscription today; one
        switching plan switches today; one awaiting a decision converts. An `Idempotency-Key` is
        required.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/trial/end",
                path_params={
                    "id_or_external_id": id_or_external_id,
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

    async def preview_end(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> TrialEndPreview:
        """Preview ending a subscription's trial now

        What `POST …/trial/end` would do today, nothing written: how the trial ends, the invoice it
        issues (the opening invoice of a conversion, priced as the checkout prices it), and the
        subscription it leaves."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/trial/end/preview",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        return decode_response(response, TrialEndPreview)

    async def extend(
        self,
        id_or_external_id: str,
        *,
        days: int | None | Unset = UNSET,
        end_date: date | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """Extend a subscription's trial

        Its end moves later, to `end_date` or by `days`, and what follows it with it: a trial cancelling
        at its end cancels on the new one, a trial switching plan switches then, billing starts on the
        new end. A trial awaiting a decision is extended from today. Refused while other changes are
        scheduled from its current end.

        :param days: Days added to the current end, at least one.
        :param end_date: The new end, exclusive.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/trial/extend",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    ExtendTrial(
                        days=days,
                        end_date=end_date,
                    ),
                    ExtendTrial,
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


class AsyncSubscriptionsTrialWithRawResponse:
    """The methods of :class:`AsyncSubscriptionsTrial`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncSubscriptionsTrial) -> None:
        self.end = async_to_raw_response_wrapper(resource.end)
        self.preview_end = async_to_raw_response_wrapper(resource.preview_end)
        self.extend = async_to_raw_response_wrapper(resource.extend)


class SubscriptionsTrial(ApiBaseSync):
    """Subscriptions trial API."""

    @property
    def with_raw_response(self) -> SubscriptionsTrialWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return SubscriptionsTrialWithRawResponse(self)

    def end(
        self,
        id_or_external_id: str,
        *,
        idempotency_key: str,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """End a subscription's trial now

        The trial ends today and its end action applies now: a converting trial starts billing today,
        its opening invoice issued; one cancelling at its end ends the subscription today; one
        switching plan switches today; one awaiting a decision converts. An `Idempotency-Key` is
        required.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/trial/end",
                path_params={
                    "id_or_external_id": id_or_external_id,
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

    def preview_end(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> TrialEndPreview:
        """Preview ending a subscription's trial now

        What `POST …/trial/end` would do today, nothing written: how the trial ends, the invoice it
        issues (the opening invoice of a conversion, priced as the checkout prices it), and the
        subscription it leaves."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/trial/end/preview",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        return decode_response(response, TrialEndPreview)

    def extend(
        self,
        id_or_external_id: str,
        *,
        days: int | None | Unset = UNSET,
        end_date: date | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """Extend a subscription's trial

        Its end moves later, to `end_date` or by `days`, and what follows it with it: a trial cancelling
        at its end cancels on the new one, a trial switching plan switches then, billing starts on the
        new end. A trial awaiting a decision is extended from today. Refused while other changes are
        scheduled from its current end.

        :param days: Days added to the current end, at least one.
        :param end_date: The new end, exclusive.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/trial/extend",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    ExtendTrial(
                        days=days,
                        end_date=end_date,
                    ),
                    ExtendTrial,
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


class SubscriptionsTrialWithRawResponse:
    """The methods of :class:`SubscriptionsTrial`, returning an :class:`APIResponse`."""

    def __init__(self, resource: SubscriptionsTrial) -> None:
        self.end = to_raw_response_wrapper(resource.end)
        self.preview_end = to_raw_response_wrapper(resource.preview_end)
        self.extend = to_raw_response_wrapper(resource.extend)
