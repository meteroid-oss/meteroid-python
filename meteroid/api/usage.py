# this file is @generated
"""Usage API."""

from __future__ import annotations

import functools
import typing as t
from datetime import datetime

from .. import models as _models
from ..models import (
    EstimateUsage,
    UnattributedUsage,
    UsageEstimate,
    UsageReport,
)
from ..serialization import UNSET, Unset, to_json_value
from ._response import async_to_raw_response_wrapper, to_raw_response_wrapper
from .common import (
    ApiBaseAsync,
    ApiBaseSync,
    ApiRequest,
    Timeout,
    decode_response,
    serialize_query_params,
)
from .usage_costs_api import (
    AsyncUsageCostsApi,
    AsyncUsageCostsApiWithRawResponse,
    UsageCostsApi,
    UsageCostsApiWithRawResponse,
)
from .usage_events import (
    AsyncUsageEvents,
    AsyncUsageEventsWithRawResponse,
    UsageEvents,
    UsageEventsWithRawResponse,
)

if t.TYPE_CHECKING:
    pass


class AsyncUsage(ApiBaseAsync):
    """Usage API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncUsageWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncUsageWithRawResponse(self)

    @functools.cached_property
    def costs(self) -> AsyncUsageCostsApi:
        """The costs API."""
        return AsyncUsageCostsApi(self._cfg, self._httpx_client)

    @functools.cached_property
    def events(self) -> AsyncUsageEvents:
        """The events API."""
        return AsyncUsageEvents(self._cfg, self._httpx_client)

    async def retrieve_for_customer(
        self,
        id_or_external_id: str,
        *,
        from_: str,
        to: str,
        metric: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> UsageReport:
        """Get a customer's usage

        Its usage of each live metric (or of `metric`) over `[from, to)`, across its subscriptions,
        split by the metric's dimensions; 366 days at most. Counts towards the usage reads' rate limit.

        :param from_: The start, inclusive: a date (midnight UTC) or an RFC 3339 date-time.
        :param to: The end, exclusive: a date or an RFC 3339 date-time, at most 366 days after `from`.
        :param metric: Only this metric, by code (or id)."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/usage",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                query_params=serialize_query_params(
                    {
                        "from": from_,
                        "to": to,
                        "metric": metric,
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
        return decode_response(response, UsageReport)

    async def retrieve_unattributed(
        self,
        id_or_external_id: str,
        *,
        from_: str | None = None,
        to: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> UnattributedUsage:
        """Get a customer's unattributed usage

        Its usage no subscription bills: while only subscriptions for resources price a metric (none
        for the customer itself), the events attributed to none of their resources.

        :param from_: The start, inclusive; the first day of the current month (UTC) when left out.
        :param to: The end, exclusive, at most 366 days after `from`; the first day of the next month when left out."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/usage/unattributed",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                query_params=serialize_query_params(
                    {
                        "from": from_,
                        "to": to,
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
        return decode_response(response, UnattributedUsage)

    async def retrieve_for_subscription(
        self,
        id_or_external_id: str,
        *,
        from_: str | None = None,
        to: str | None = None,
        metric: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> UsageReport:
        """Get a subscription's usage

        Usage of each metric it bills over `[from, to)`, the current period by default. For the
        current period it also carries, in beta, the costs so far and where the period is heading
        (`projected_quantity`, `projected_costs`, `projected_totals`). That reading, quantities
        included, is shared for up to 30 seconds (`computed_at`); sending events drops it, but
        metering takes a few seconds to count them. To poll for events just sent, pass `from` and
        `to`: a range is read afresh each time. Counts towards the usage reads' rate limit.

        :param from_: The start, inclusive: a date or an RFC 3339 date-time; the current period's start when left out.
        :param to: The end, exclusive, at most 366 days after `from`; the current period's end when left out.
        :param metric: Only this metric, by code (or id)."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/subscriptions/{id_or_external_id}/usage",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                query_params=serialize_query_params(
                    {
                        "from": from_,
                        "to": to,
                        "metric": metric,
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
        return decode_response(response, UsageReport)

    async def estimate(
        self,
        id_or_external_id: str,
        *,
        code: str,
        properties: dict[str, str | float | bool] | None = None,
        timestamp: datetime | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> UsageEstimate:
        """Estimate an event's fee

        Plan feature.

        What the event would add to the subscription's next invoice if ingested now, given this
        period's usage; nothing is written. With tiers, volumes or packages, it is what the period's
        price gains with the event. Before discounts, credits and tax. Counts towards the usage reads'
        rate limit.

        :param code: The event code (`api_calls`): every metric of this code the subscription bills prices it.
        :param properties: As ingested: what metrics filter, group and aggregate by.
        :param timestamp: RFC 3339, within the subscription's current period; now when left out."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/usage/estimate",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                json_body=to_json_value(
                    EstimateUsage(
                        code=code,
                        properties=properties,
                        timestamp=timestamp,
                    ),
                    EstimateUsage,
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
        return decode_response(response, UsageEstimate)

    async def retrieve_summary(
        self,
        *,
        from_: str,
        to: str,
        metric: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> UsageReport:
        """Get the usage summary

        The tenant's usage of each live metric (or of `metric`) over `[from, to)`, all customers
        together; 366 days at most. Counts towards the usage reads' rate limit.

        :param from_: The start, inclusive: a date (midnight UTC) or an RFC 3339 date-time.
        :param to: The end, exclusive: a date or an RFC 3339 date-time, at most 366 days after `from`.
        :param metric: Only this metric, by code (or id)."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/usage/summary",
                query_params=serialize_query_params(
                    {
                        "from": from_,
                        "to": to,
                        "metric": metric,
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
        return decode_response(response, UsageReport)


class AsyncUsageWithRawResponse:
    """The methods of :class:`AsyncUsage`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncUsage) -> None:
        self._resource = resource
        self.retrieve_for_customer = async_to_raw_response_wrapper(
            resource.retrieve_for_customer
        )
        self.retrieve_unattributed = async_to_raw_response_wrapper(
            resource.retrieve_unattributed
        )
        self.retrieve_for_subscription = async_to_raw_response_wrapper(
            resource.retrieve_for_subscription
        )
        self.estimate = async_to_raw_response_wrapper(resource.estimate)
        self.retrieve_summary = async_to_raw_response_wrapper(resource.retrieve_summary)

    @property
    def costs(self) -> AsyncUsageCostsApiWithRawResponse:
        """The costs API."""
        return AsyncUsageCostsApiWithRawResponse(self._resource.costs)

    @property
    def events(self) -> AsyncUsageEventsWithRawResponse:
        """The events API."""
        return AsyncUsageEventsWithRawResponse(self._resource.events)


class Usage(ApiBaseSync):
    """Usage API."""

    @property
    def with_raw_response(self) -> UsageWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return UsageWithRawResponse(self)

    @functools.cached_property
    def costs(self) -> UsageCostsApi:
        """The costs API."""
        return UsageCostsApi(self._cfg, self._httpx_client)

    @functools.cached_property
    def events(self) -> UsageEvents:
        """The events API."""
        return UsageEvents(self._cfg, self._httpx_client)

    def retrieve_for_customer(
        self,
        id_or_external_id: str,
        *,
        from_: str,
        to: str,
        metric: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> UsageReport:
        """Get a customer's usage

        Its usage of each live metric (or of `metric`) over `[from, to)`, across its subscriptions,
        split by the metric's dimensions; 366 days at most. Counts towards the usage reads' rate limit.

        :param from_: The start, inclusive: a date (midnight UTC) or an RFC 3339 date-time.
        :param to: The end, exclusive: a date or an RFC 3339 date-time, at most 366 days after `from`.
        :param metric: Only this metric, by code (or id)."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/usage",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                query_params=serialize_query_params(
                    {
                        "from": from_,
                        "to": to,
                        "metric": metric,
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
        return decode_response(response, UsageReport)

    def retrieve_unattributed(
        self,
        id_or_external_id: str,
        *,
        from_: str | None = None,
        to: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> UnattributedUsage:
        """Get a customer's unattributed usage

        Its usage no subscription bills: while only subscriptions for resources price a metric (none
        for the customer itself), the events attributed to none of their resources.

        :param from_: The start, inclusive; the first day of the current month (UTC) when left out.
        :param to: The end, exclusive, at most 366 days after `from`; the first day of the next month when left out."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/usage/unattributed",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                query_params=serialize_query_params(
                    {
                        "from": from_,
                        "to": to,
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
        return decode_response(response, UnattributedUsage)

    def retrieve_for_subscription(
        self,
        id_or_external_id: str,
        *,
        from_: str | None = None,
        to: str | None = None,
        metric: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> UsageReport:
        """Get a subscription's usage

        Usage of each metric it bills over `[from, to)`, the current period by default. For the
        current period it also carries, in beta, the costs so far and where the period is heading
        (`projected_quantity`, `projected_costs`, `projected_totals`). That reading, quantities
        included, is shared for up to 30 seconds (`computed_at`); sending events drops it, but
        metering takes a few seconds to count them. To poll for events just sent, pass `from` and
        `to`: a range is read afresh each time. Counts towards the usage reads' rate limit.

        :param from_: The start, inclusive: a date or an RFC 3339 date-time; the current period's start when left out.
        :param to: The end, exclusive, at most 366 days after `from`; the current period's end when left out.
        :param metric: Only this metric, by code (or id)."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/subscriptions/{id_or_external_id}/usage",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                query_params=serialize_query_params(
                    {
                        "from": from_,
                        "to": to,
                        "metric": metric,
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
        return decode_response(response, UsageReport)

    def estimate(
        self,
        id_or_external_id: str,
        *,
        code: str,
        properties: dict[str, str | float | bool] | None = None,
        timestamp: datetime | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> UsageEstimate:
        """Estimate an event's fee

        Plan feature.

        What the event would add to the subscription's next invoice if ingested now, given this
        period's usage; nothing is written. With tiers, volumes or packages, it is what the period's
        price gains with the event. Before discounts, credits and tax. Counts towards the usage reads'
        rate limit.

        :param code: The event code (`api_calls`): every metric of this code the subscription bills prices it.
        :param properties: As ingested: what metrics filter, group and aggregate by.
        :param timestamp: RFC 3339, within the subscription's current period; now when left out."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/usage/estimate",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                json_body=to_json_value(
                    EstimateUsage(
                        code=code,
                        properties=properties,
                        timestamp=timestamp,
                    ),
                    EstimateUsage,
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
        return decode_response(response, UsageEstimate)

    def retrieve_summary(
        self,
        *,
        from_: str,
        to: str,
        metric: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> UsageReport:
        """Get the usage summary

        The tenant's usage of each live metric (or of `metric`) over `[from, to)`, all customers
        together; 366 days at most. Counts towards the usage reads' rate limit.

        :param from_: The start, inclusive: a date (midnight UTC) or an RFC 3339 date-time.
        :param to: The end, exclusive: a date or an RFC 3339 date-time, at most 366 days after `from`.
        :param metric: Only this metric, by code (or id)."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/usage/summary",
                query_params=serialize_query_params(
                    {
                        "from": from_,
                        "to": to,
                        "metric": metric,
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
        return decode_response(response, UsageReport)


class UsageWithRawResponse:
    """The methods of :class:`Usage`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Usage) -> None:
        self._resource = resource
        self.retrieve_for_customer = to_raw_response_wrapper(
            resource.retrieve_for_customer
        )
        self.retrieve_unattributed = to_raw_response_wrapper(
            resource.retrieve_unattributed
        )
        self.retrieve_for_subscription = to_raw_response_wrapper(
            resource.retrieve_for_subscription
        )
        self.estimate = to_raw_response_wrapper(resource.estimate)
        self.retrieve_summary = to_raw_response_wrapper(resource.retrieve_summary)

    @property
    def costs(self) -> UsageCostsApiWithRawResponse:
        """The costs API."""
        return UsageCostsApiWithRawResponse(self._resource.costs)

    @property
    def events(self) -> UsageEventsWithRawResponse:
        """The events API."""
        return UsageEventsWithRawResponse(self._resource.events)
