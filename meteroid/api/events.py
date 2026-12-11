# this file is @generated
"""Events API."""

from __future__ import annotations

import typing as t
from datetime import datetime

from .. import models as _models
from ..models import (
    AmendEvent,
    EventChange,
    IngestEvent,
    IngestEvents,
    IngestEventsResult,
    IngestSegmentEventsCustomer,
    IngestSegmentEventsCustomerLiteral,
    SegmentTrackEvent,
    VoidEvent,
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
    serialize_query_params,
)

if t.TYPE_CHECKING:
    from ..models import (
        IngestEventParam,
        SegmentTrackEventParam,
    )


class AsyncEvents(ApiBaseAsync):
    """Events API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncEventsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncEventsWithRawResponse(self)

    async def ingest(
        self,
        *,
        events: t.Sequence[IngestEvent | IngestEventParam],
        allow_backfilling: bool | None = None,
        allow_partial_failures: bool | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> IngestEventsResult:
        """Ingest events

        1 to 500 events a request, the body 1 MB at most. Properties are stored as text (`1048576`,
        `true`).

        Events are deduplicated by `event_id` and `customer` for 35 days: the first copy is kept,
        later ones are ignored even if they differ. An event dated in an invoiced period is stored
        but never billed.

        One rejected event refuses the whole batch (`422 validation_failed`, each at its pointer in
        `errors`, like `/events/3/customer`); resending the fixed batch is safe. With
        `allow_partial_failures`, the others are ingested and `rejected` lists the refused ones.

        :param allow_backfilling: Accept timestamps up to 13 months in the past, not 24 hours. `false` by default.
        :param allow_partial_failures: Ingest the accepted events of a batch some events are rejected from, and answer which were. `false` by default: one rejected event refuses the whole batch (`422`).
        :param events: The events, 1 to 500.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/events/ingest",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    IngestEvents(
                        allow_backfilling=allow_backfilling,
                        allow_partial_failures=allow_partial_failures,
                        events=events,
                    ),
                    IngestEvents,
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
        return decode_response(response, IngestEventsResult)

    async def ingest_segment(
        self,
        body: t.Sequence[SegmentTrackEvent | SegmentTrackEventParam],
        *,
        customer: IngestSegmentEventsCustomer
        | IngestSegmentEventsCustomerLiteral
        | None = None,
        allow_backfilling: bool | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> IngestEventsResult:
        """Ingest Segment events

        Plan feature.

        For Segment's Webhooks (Actions) destination: one `track` event or up to 4,000, the body
        1 MB at most. `messageId` is the `event_id`, `event` the code, and the customer the alias in
        `context.groupId` (or `groupId`), or in `userId` with `customer=user`. Timestamps follow
        `/events/ingest`.

        `rejected` lists refused events at their pointer (`/3/userId`). A `429` ingests nothing;
        after a `503`, `detail` names the first event not ingested. Resending is safe: events are
        deduplicated by `messageId` and customer for 35 days. Pick `customer` once per source, or
        the same events are billed again to other customers.

        :param customer: Which identity is the customer's alias: `group` (the default) or `user`.
        :param allow_backfilling: Accept timestamps up to 13 months ago instead of 24 hours.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/events/segment",
                query_params=serialize_query_params(
                    {
                        "customer": customer,
                        "allow_backfilling": allow_backfilling,
                    },
                ),
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(body, list[SegmentTrackEvent]),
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
        return decode_response(response, IngestEventsResult)

    async def amend(
        self,
        id: str,
        *,
        customer: str,
        properties: dict[str, str | float | bool],
        timestamp: datetime,
        allow_backfilling: bool | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> EventChange:
        """Amend an event

        Plan feature.

        Replaces an ingested event's timestamp and properties, asynchronously. To change its code or
        customer, void it and send a new one. Only for events ingested in the last 35 days, neither
        timestamp in an invoiced period; tenants keeping the last copy of events resend instead. A
        just-ingested event can answer `404`: wait for one change to show before the next (the
        latest `ingested_at` wins).

        :param allow_backfilling: Accept a timestamp up to 13 months in the past, not 24 hours. `false` by default.
        :param customer: The event's customer: its Meteroid id or its external id.
        :param properties: The corrected properties, as an ingested event's: they replace the stored ones.
        :param timestamp: RFC 3339. Between 24 hours ago and 1 hour from now, or up to 13 months ago with `allow_backfilling`.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/events/{id}/amend",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    AmendEvent(
                        allow_backfilling=allow_backfilling,
                        customer=customer,
                        properties=properties,
                        timestamp=timestamp,
                    ),
                    AmendEvent,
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
        return decode_response(response, EventChange)

    async def void(
        self,
        id: str,
        *,
        customer: str,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> EventChange:
        """Void an event

        Plan feature.

        Voids an ingested event, asynchronously. Only for events ingested in the last 35 days,
        outside an invoiced period; tenants keeping the last copy of events resend instead. A
        just-ingested event, or a retried void already applied, can answer `404`: wait for one
        change to show before the next.

        :param customer: The event's customer: its Meteroid id or its external id.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/events/{id}/void",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    VoidEvent(
                        customer=customer,
                    ),
                    VoidEvent,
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
        return decode_response(response, EventChange)


class AsyncEventsWithRawResponse:
    """The methods of :class:`AsyncEvents`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncEvents) -> None:
        self.ingest = async_to_raw_response_wrapper(resource.ingest)
        self.ingest_segment = async_to_raw_response_wrapper(resource.ingest_segment)
        self.amend = async_to_raw_response_wrapper(resource.amend)
        self.void = async_to_raw_response_wrapper(resource.void)


class Events(ApiBaseSync):
    """Events API."""

    @property
    def with_raw_response(self) -> EventsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return EventsWithRawResponse(self)

    def ingest(
        self,
        *,
        events: t.Sequence[IngestEvent | IngestEventParam],
        allow_backfilling: bool | None = None,
        allow_partial_failures: bool | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> IngestEventsResult:
        """Ingest events

        1 to 500 events a request, the body 1 MB at most. Properties are stored as text (`1048576`,
        `true`).

        Events are deduplicated by `event_id` and `customer` for 35 days: the first copy is kept,
        later ones are ignored even if they differ. An event dated in an invoiced period is stored
        but never billed.

        One rejected event refuses the whole batch (`422 validation_failed`, each at its pointer in
        `errors`, like `/events/3/customer`); resending the fixed batch is safe. With
        `allow_partial_failures`, the others are ingested and `rejected` lists the refused ones.

        :param allow_backfilling: Accept timestamps up to 13 months in the past, not 24 hours. `false` by default.
        :param allow_partial_failures: Ingest the accepted events of a batch some events are rejected from, and answer which were. `false` by default: one rejected event refuses the whole batch (`422`).
        :param events: The events, 1 to 500.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/events/ingest",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    IngestEvents(
                        allow_backfilling=allow_backfilling,
                        allow_partial_failures=allow_partial_failures,
                        events=events,
                    ),
                    IngestEvents,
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
        return decode_response(response, IngestEventsResult)

    def ingest_segment(
        self,
        body: t.Sequence[SegmentTrackEvent | SegmentTrackEventParam],
        *,
        customer: IngestSegmentEventsCustomer
        | IngestSegmentEventsCustomerLiteral
        | None = None,
        allow_backfilling: bool | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> IngestEventsResult:
        """Ingest Segment events

        Plan feature.

        For Segment's Webhooks (Actions) destination: one `track` event or up to 4,000, the body
        1 MB at most. `messageId` is the `event_id`, `event` the code, and the customer the alias in
        `context.groupId` (or `groupId`), or in `userId` with `customer=user`. Timestamps follow
        `/events/ingest`.

        `rejected` lists refused events at their pointer (`/3/userId`). A `429` ingests nothing;
        after a `503`, `detail` names the first event not ingested. Resending is safe: events are
        deduplicated by `messageId` and customer for 35 days. Pick `customer` once per source, or
        the same events are billed again to other customers.

        :param customer: Which identity is the customer's alias: `group` (the default) or `user`.
        :param allow_backfilling: Accept timestamps up to 13 months ago instead of 24 hours.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/events/segment",
                query_params=serialize_query_params(
                    {
                        "customer": customer,
                        "allow_backfilling": allow_backfilling,
                    },
                ),
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(body, list[SegmentTrackEvent]),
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
        return decode_response(response, IngestEventsResult)

    def amend(
        self,
        id: str,
        *,
        customer: str,
        properties: dict[str, str | float | bool],
        timestamp: datetime,
        allow_backfilling: bool | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> EventChange:
        """Amend an event

        Plan feature.

        Replaces an ingested event's timestamp and properties, asynchronously. To change its code or
        customer, void it and send a new one. Only for events ingested in the last 35 days, neither
        timestamp in an invoiced period; tenants keeping the last copy of events resend instead. A
        just-ingested event can answer `404`: wait for one change to show before the next (the
        latest `ingested_at` wins).

        :param allow_backfilling: Accept a timestamp up to 13 months in the past, not 24 hours. `false` by default.
        :param customer: The event's customer: its Meteroid id or its external id.
        :param properties: The corrected properties, as an ingested event's: they replace the stored ones.
        :param timestamp: RFC 3339. Between 24 hours ago and 1 hour from now, or up to 13 months ago with `allow_backfilling`.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/events/{id}/amend",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    AmendEvent(
                        allow_backfilling=allow_backfilling,
                        customer=customer,
                        properties=properties,
                        timestamp=timestamp,
                    ),
                    AmendEvent,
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
        return decode_response(response, EventChange)

    def void(
        self,
        id: str,
        *,
        customer: str,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> EventChange:
        """Void an event

        Plan feature.

        Voids an ingested event, asynchronously. Only for events ingested in the last 35 days,
        outside an invoiced period; tenants keeping the last copy of events resend instead. A
        just-ingested event, or a retried void already applied, can answer `404`: wait for one
        change to show before the next.

        :param customer: The event's customer: its Meteroid id or its external id.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/events/{id}/void",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    VoidEvent(
                        customer=customer,
                    ),
                    VoidEvent,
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
        return decode_response(response, EventChange)


class EventsWithRawResponse:
    """The methods of :class:`Events`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Events) -> None:
        self.ingest = to_raw_response_wrapper(resource.ingest)
        self.ingest_segment = to_raw_response_wrapper(resource.ingest_segment)
        self.amend = to_raw_response_wrapper(resource.amend)
        self.void = to_raw_response_wrapper(resource.void)
