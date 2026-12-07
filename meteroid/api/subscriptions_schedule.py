# this file is @generated
"""Subscriptions schedule API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    Schedule,
    Subscription,
)
from ..serialization import UNSET, Unset
from ._response import async_to_raw_response_wrapper, to_raw_response_wrapper
from .common import (
    ApiBaseAsync,
    ApiBaseSync,
    ApiRequest,
    Timeout,
    decode_response,
)


class AsyncSubscriptionsSchedule(ApiBaseAsync):
    """Subscriptions schedule API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncSubscriptionsScheduleWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncSubscriptionsScheduleWithRawResponse(self)

    async def retrieve(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Schedule:
        """Get a subscription's schedule

        The changes waiting for their date, soonest first: plan changes, cancellations and amendments
        scheduled for the period's end or a date. `DELETE …/schedule/{id}` revokes one."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/subscriptions/{id_or_external_id}/schedule",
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
        return decode_response(response, Schedule)

    async def revoke(
        self,
        id_or_external_id: str,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """Revoke a scheduled change

        Withdraws a change waiting for its date, by its id in `GET …/schedule` (or the
        `scheduled_change` its change answered): a plan change, an amendment or a cancellation (for a
        cancellation, the same as `POST …/cancel/revoke`). The subscription stays as it is."""
        response = await self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/subscriptions/{id_or_external_id}/schedule/{id}",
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
        return decode_response(response, Subscription)


class AsyncSubscriptionsScheduleWithRawResponse:
    """The methods of :class:`AsyncSubscriptionsSchedule`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncSubscriptionsSchedule) -> None:
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.revoke = async_to_raw_response_wrapper(resource.revoke)


class SubscriptionsSchedule(ApiBaseSync):
    """Subscriptions schedule API."""

    @property
    def with_raw_response(self) -> SubscriptionsScheduleWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return SubscriptionsScheduleWithRawResponse(self)

    def retrieve(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Schedule:
        """Get a subscription's schedule

        The changes waiting for their date, soonest first: plan changes, cancellations and amendments
        scheduled for the period's end or a date. `DELETE …/schedule/{id}` revokes one."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/subscriptions/{id_or_external_id}/schedule",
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
        return decode_response(response, Schedule)

    def revoke(
        self,
        id_or_external_id: str,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """Revoke a scheduled change

        Withdraws a change waiting for its date, by its id in `GET …/schedule` (or the
        `scheduled_change` its change answered): a plan change, an amendment or a cancellation (for a
        cancellation, the same as `POST …/cancel/revoke`). The subscription stays as it is."""
        response = self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/subscriptions/{id_or_external_id}/schedule/{id}",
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
        return decode_response(response, Subscription)


class SubscriptionsScheduleWithRawResponse:
    """The methods of :class:`SubscriptionsSchedule`, returning an :class:`APIResponse`."""

    def __init__(self, resource: SubscriptionsSchedule) -> None:
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.revoke = to_raw_response_wrapper(resource.revoke)
