# this file is @generated
"""Subscriptions scheduled changes API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    ScheduledChangeList,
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


class AsyncSubscriptionsScheduledChanges(ApiBaseAsync):
    """Subscriptions scheduled changes API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncSubscriptionsScheduledChangesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncSubscriptionsScheduledChangesWithRawResponse(self)

    async def list(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ScheduledChangeList:
        """List a subscription's scheduled changes

        The changes waiting for their date, soonest first: plan changes, cancellations, amendments and
        phases (Enterprise) scheduled for the period's end or a date. `DELETE
        …/scheduled-changes/{id}` revokes one."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/subscriptions/{id_or_external_id}/scheduled-changes",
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
        return decode_response(response, ScheduledChangeList)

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

        Withdraws a change waiting for its date, by its id in `GET …/scheduled-changes` (or the
        `scheduled_change` its change answered): a plan change, an amendment or a cancellation (for a
        cancellation, the same as `POST …/cancel/revoke`). The subscription stays as it is."""
        response = await self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/subscriptions/{id_or_external_id}/scheduled-changes/{id}",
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


class AsyncSubscriptionsScheduledChangesWithRawResponse:
    """The methods of :class:`AsyncSubscriptionsScheduledChanges`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncSubscriptionsScheduledChanges) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.revoke = async_to_raw_response_wrapper(resource.revoke)


class SubscriptionsScheduledChanges(ApiBaseSync):
    """Subscriptions scheduled changes API."""

    @property
    def with_raw_response(self) -> SubscriptionsScheduledChangesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return SubscriptionsScheduledChangesWithRawResponse(self)

    def list(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ScheduledChangeList:
        """List a subscription's scheduled changes

        The changes waiting for their date, soonest first: plan changes, cancellations, amendments and
        phases (Enterprise) scheduled for the period's end or a date. `DELETE
        …/scheduled-changes/{id}` revokes one."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/subscriptions/{id_or_external_id}/scheduled-changes",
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
        return decode_response(response, ScheduledChangeList)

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

        Withdraws a change waiting for its date, by its id in `GET …/scheduled-changes` (or the
        `scheduled_change` its change answered): a plan change, an amendment or a cancellation (for a
        cancellation, the same as `POST …/cancel/revoke`). The subscription stays as it is."""
        response = self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/subscriptions/{id_or_external_id}/scheduled-changes/{id}",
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


class SubscriptionsScheduledChangesWithRawResponse:
    """The methods of :class:`SubscriptionsScheduledChanges`, returning an :class:`APIResponse`."""

    def __init__(self, resource: SubscriptionsScheduledChanges) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.revoke = to_raw_response_wrapper(resource.revoke)
