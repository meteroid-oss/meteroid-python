# this file is @generated
"""Usage costs subscription API."""

from __future__ import annotations

import typing as t
from datetime import datetime

from .. import models as _models
from ..models import (
    ListSubscriptionUsageCostsGranularity,
    ListSubscriptionUsageCostsGranularityLiteral,
    UsageCostListResponse,
    UsageEvent,
    UsageEventListResponse,
)
from ..serialization import UNSET, Unset
from ._pages import (
    AsyncUsageCostsSubscriptionListEventsPage,
    UsageCostsSubscriptionListEventsPage,
)
from ._pagination import (
    AsyncPaginator,
    CursorPaging,
)
from ._response import async_to_raw_response_wrapper, to_raw_response_wrapper
from .common import (
    ApiBaseAsync,
    ApiBaseSync,
    ApiRequest,
    Timeout,
    decode_response,
    serialize_query_params,
)


class AsyncUsageCostsSubscription(ApiBaseAsync):
    """Usage costs subscription API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncUsageCostsSubscriptionWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncUsageCostsSubscriptionWithRawResponse(self)

    async def list_costs(
        self,
        subscription_id: str,
        *,
        metric: str,
        granularity: ListSubscriptionUsageCostsGranularity
        | ListSubscriptionUsageCostsGranularityLiteral,
        from_: datetime,
        to: datetime,
        group_by: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> UsageCostListResponse:
        """List a subscription's usage costs over time

        Beta: this operation may change in a minor release.

        The subscription's usage of one billable metric and what it costs, as for a customer but
        counting only the events the subscription bills (for a subscription for a resource, those
        attributed to it) and only its own billing periods. The range is at most 93 days.

        Beta: the request and response shapes of this endpoint may change before general availability.

        :param metric: Billable metric, by ID or code.
        :param group_by: Event property to split the usage by.
        :param from_: Start of the range, inclusive.
        :param to: End of the range, exclusive. At most 93 days after `from`."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v1/usage/subscription/{subscription_id}/costs",
                path_params={
                    "subscription_id": subscription_id,
                },
                query_params=serialize_query_params(
                    {
                        "metric": metric,
                        "group_by": group_by,
                        "granularity": granularity,
                        "from": from_,
                        "to": to,
                    },
                ),
                error_types={
                    "default": _models.RestErrorResponse,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )
        return decode_response(response, UsageCostListResponse)

    def list_events(
        self,
        subscription_id: str,
        *,
        metric: str,
        from_: datetime,
        to: datetime,
        cursor: str | None = None,
        limit: int | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[UsageEvent, AsyncUsageCostsSubscriptionListEventsPage]:
        """List a subscription's usage events with their cost

        Beta: this operation may change in a minor release.

        The events of one billable metric that the subscription bills, oldest first: with a usage
        filter, only the customer's events matching it; without, those no other subscription's filter
        claims. Costs are as for the customer's events. The range is at most 93 days.

        Beta: the request and response shapes of this endpoint may change before general availability.

        :param metric: Billable metric, by ID or code.
        :param from_: Start of the range, inclusive.
        :param to: End of the range, exclusive. At most 93 days after `from`.
        :param cursor: The `next_cursor` of the previous page.
        :param limit: Page size, 100 by default and 500 at most."""

        async def fetch(page_param: str | None) -> UsageEventListResponse:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v1/usage/subscription/{subscription_id}/events",
                    path_params={
                        "subscription_id": subscription_id,
                    },
                    query_params=serialize_query_params(
                        {
                            "metric": metric,
                            "from": from_,
                            "to": to,
                            "cursor": page_param,
                            "limit": limit,
                        },
                    ),
                    error_types={
                        "default": _models.RestErrorResponse,
                    },
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    max_retries=max_retries,
                )
            )
            return decode_response(response, UsageEventListResponse)

        paging = CursorPaging[UsageEventListResponse, UsageEvent](
            items=lambda body: body.data,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncUsageCostsSubscriptionListEventsPage._first(
                fetch, cursor, paging
            )
        )


class AsyncUsageCostsSubscriptionWithRawResponse:
    """The methods of :class:`AsyncUsageCostsSubscription`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncUsageCostsSubscription) -> None:
        self.list_costs = async_to_raw_response_wrapper(resource.list_costs)
        self.list_events = async_to_raw_response_wrapper(resource.list_events)


class UsageCostsSubscription(ApiBaseSync):
    """Usage costs subscription API."""

    @property
    def with_raw_response(self) -> UsageCostsSubscriptionWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return UsageCostsSubscriptionWithRawResponse(self)

    def list_costs(
        self,
        subscription_id: str,
        *,
        metric: str,
        granularity: ListSubscriptionUsageCostsGranularity
        | ListSubscriptionUsageCostsGranularityLiteral,
        from_: datetime,
        to: datetime,
        group_by: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> UsageCostListResponse:
        """List a subscription's usage costs over time

        Beta: this operation may change in a minor release.

        The subscription's usage of one billable metric and what it costs, as for a customer but
        counting only the events the subscription bills (for a subscription for a resource, those
        attributed to it) and only its own billing periods. The range is at most 93 days.

        Beta: the request and response shapes of this endpoint may change before general availability.

        :param metric: Billable metric, by ID or code.
        :param group_by: Event property to split the usage by.
        :param from_: Start of the range, inclusive.
        :param to: End of the range, exclusive. At most 93 days after `from`."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v1/usage/subscription/{subscription_id}/costs",
                path_params={
                    "subscription_id": subscription_id,
                },
                query_params=serialize_query_params(
                    {
                        "metric": metric,
                        "group_by": group_by,
                        "granularity": granularity,
                        "from": from_,
                        "to": to,
                    },
                ),
                error_types={
                    "default": _models.RestErrorResponse,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )
        return decode_response(response, UsageCostListResponse)

    def list_events(
        self,
        subscription_id: str,
        *,
        metric: str,
        from_: datetime,
        to: datetime,
        cursor: str | None = None,
        limit: int | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> UsageCostsSubscriptionListEventsPage:
        """List a subscription's usage events with their cost

        Beta: this operation may change in a minor release.

        The events of one billable metric that the subscription bills, oldest first: with a usage
        filter, only the customer's events matching it; without, those no other subscription's filter
        claims. Costs are as for the customer's events. The range is at most 93 days.

        Beta: the request and response shapes of this endpoint may change before general availability.

        :param metric: Billable metric, by ID or code.
        :param from_: Start of the range, inclusive.
        :param to: End of the range, exclusive. At most 93 days after `from`.
        :param cursor: The `next_cursor` of the previous page.
        :param limit: Page size, 100 by default and 500 at most."""

        def fetch(page_param: str | None) -> UsageEventListResponse:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v1/usage/subscription/{subscription_id}/events",
                    path_params={
                        "subscription_id": subscription_id,
                    },
                    query_params=serialize_query_params(
                        {
                            "metric": metric,
                            "from": from_,
                            "to": to,
                            "cursor": page_param,
                            "limit": limit,
                        },
                    ),
                    error_types={
                        "default": _models.RestErrorResponse,
                    },
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    max_retries=max_retries,
                )
            )
            return decode_response(response, UsageEventListResponse)

        paging = CursorPaging[UsageEventListResponse, UsageEvent](
            items=lambda body: body.data,
            next_cursor=lambda body: body.next_cursor,
        )
        return UsageCostsSubscriptionListEventsPage._first(fetch, cursor, paging)


class UsageCostsSubscriptionWithRawResponse:
    """The methods of :class:`UsageCostsSubscription`, returning an :class:`APIResponse`."""

    def __init__(self, resource: UsageCostsSubscription) -> None:
        self.list_costs = to_raw_response_wrapper(resource.list_costs)
        self.list_events = to_raw_response_wrapper(resource.list_events)
