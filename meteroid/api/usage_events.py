# this file is @generated
"""Usage events API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    UsageEvent,
    UsageEventList,
)
from ..serialization import UNSET, Unset
from ._pages import (
    AsyncUsageEventsListForCustomerPage,
    AsyncUsageEventsListForSubscriptionPage,
    UsageEventsListForCustomerPage,
    UsageEventsListForSubscriptionPage,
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


class AsyncUsageEvents(ApiBaseAsync):
    """Usage events API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncUsageEventsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncUsageEventsWithRawResponse(self)

    def list_for_customer(
        self,
        id_or_external_id: str,
        *,
        metric: str,
        from_: str,
        to: str,
        limit: int | None = None,
        after: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[UsageEvent, AsyncUsageEventsListForCustomerPage]:
        """List a customer's usage events

        Plan feature.

        One metric's events, oldest first, paged by cursor, each with the units it adds and its cost
        at the price in force. At most 93 days.

        :param metric: The metric, by code (or id).
        :param from_: The start, inclusive: a date or an RFC 3339 date-time.
        :param to: The end, exclusive; at most 93 days after `from`.
        :param limit: How many events, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`)."""

        async def fetch(page_param: str | None) -> UsageEventList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/customers/{id_or_external_id}/usage/events",
                    path_params={
                        "id_or_external_id": id_or_external_id,
                    },
                    query_params=serialize_query_params(
                        {
                            "metric": metric,
                            "from": from_,
                            "to": to,
                            "limit": limit,
                            "after": page_param,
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
            return decode_response(response, UsageEventList)

        paging = CursorPaging[UsageEventList, UsageEvent](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncUsageEventsListForCustomerPage._first(fetch, after, paging)
        )

    def list_for_subscription(
        self,
        id_or_external_id: str,
        *,
        metric: str,
        from_: str,
        to: str,
        limit: int | None = None,
        after: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[UsageEvent, AsyncUsageEventsListForSubscriptionPage]:
        """List a subscription's usage events

        Plan feature.

        The events of one metric the subscription bills, oldest first, paged by cursor: with a usage
        filter, the customer's events matching it; without, those no other subscription's filter
        claims. At most 93 days.

        :param metric: The metric, by code (or id).
        :param from_: The start, inclusive: a date or an RFC 3339 date-time.
        :param to: The end, exclusive; at most 93 days after `from`.
        :param limit: How many events, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`)."""

        async def fetch(page_param: str | None) -> UsageEventList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/subscriptions/{id_or_external_id}/usage/events",
                    path_params={
                        "id_or_external_id": id_or_external_id,
                    },
                    query_params=serialize_query_params(
                        {
                            "metric": metric,
                            "from": from_,
                            "to": to,
                            "limit": limit,
                            "after": page_param,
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
            return decode_response(response, UsageEventList)

        paging = CursorPaging[UsageEventList, UsageEvent](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncUsageEventsListForSubscriptionPage._first(fetch, after, paging)
        )


class AsyncUsageEventsWithRawResponse:
    """The methods of :class:`AsyncUsageEvents`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncUsageEvents) -> None:
        self.list_for_customer = async_to_raw_response_wrapper(
            resource.list_for_customer
        )
        self.list_for_subscription = async_to_raw_response_wrapper(
            resource.list_for_subscription
        )


class UsageEvents(ApiBaseSync):
    """Usage events API."""

    @property
    def with_raw_response(self) -> UsageEventsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return UsageEventsWithRawResponse(self)

    def list_for_customer(
        self,
        id_or_external_id: str,
        *,
        metric: str,
        from_: str,
        to: str,
        limit: int | None = None,
        after: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> UsageEventsListForCustomerPage:
        """List a customer's usage events

        Plan feature.

        One metric's events, oldest first, paged by cursor, each with the units it adds and its cost
        at the price in force. At most 93 days.

        :param metric: The metric, by code (or id).
        :param from_: The start, inclusive: a date or an RFC 3339 date-time.
        :param to: The end, exclusive; at most 93 days after `from`.
        :param limit: How many events, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`)."""

        def fetch(page_param: str | None) -> UsageEventList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/customers/{id_or_external_id}/usage/events",
                    path_params={
                        "id_or_external_id": id_or_external_id,
                    },
                    query_params=serialize_query_params(
                        {
                            "metric": metric,
                            "from": from_,
                            "to": to,
                            "limit": limit,
                            "after": page_param,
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
            return decode_response(response, UsageEventList)

        paging = CursorPaging[UsageEventList, UsageEvent](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return UsageEventsListForCustomerPage._first(fetch, after, paging)

    def list_for_subscription(
        self,
        id_or_external_id: str,
        *,
        metric: str,
        from_: str,
        to: str,
        limit: int | None = None,
        after: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> UsageEventsListForSubscriptionPage:
        """List a subscription's usage events

        Plan feature.

        The events of one metric the subscription bills, oldest first, paged by cursor: with a usage
        filter, the customer's events matching it; without, those no other subscription's filter
        claims. At most 93 days.

        :param metric: The metric, by code (or id).
        :param from_: The start, inclusive: a date or an RFC 3339 date-time.
        :param to: The end, exclusive; at most 93 days after `from`.
        :param limit: How many events, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`)."""

        def fetch(page_param: str | None) -> UsageEventList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/subscriptions/{id_or_external_id}/usage/events",
                    path_params={
                        "id_or_external_id": id_or_external_id,
                    },
                    query_params=serialize_query_params(
                        {
                            "metric": metric,
                            "from": from_,
                            "to": to,
                            "limit": limit,
                            "after": page_param,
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
            return decode_response(response, UsageEventList)

        paging = CursorPaging[UsageEventList, UsageEvent](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return UsageEventsListForSubscriptionPage._first(fetch, after, paging)


class UsageEventsWithRawResponse:
    """The methods of :class:`UsageEvents`, returning an :class:`APIResponse`."""

    def __init__(self, resource: UsageEvents) -> None:
        self.list_for_customer = to_raw_response_wrapper(resource.list_for_customer)
        self.list_for_subscription = to_raw_response_wrapper(
            resource.list_for_subscription
        )
