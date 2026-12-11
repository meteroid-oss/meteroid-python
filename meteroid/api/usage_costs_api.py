# this file is @generated
"""Usage costs API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    Granularity,
    GranularityLiteral,
    UsageCosts,
)
from ..serialization import UNSET, Unset
from ._response import async_to_raw_response_wrapper, to_raw_response_wrapper
from .common import (
    ApiBaseAsync,
    ApiBaseSync,
    ApiRequest,
    Timeout,
    decode_response,
    serialize_query_params,
)


class AsyncUsageCostsApi(ApiBaseAsync):
    """Usage costs API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncUsageCostsApiWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncUsageCostsApiWithRawResponse(self)

    async def list_for_customer(
        self,
        id_or_external_id: str,
        *,
        metric: str,
        granularity: Granularity | GranularityLiteral | str,
        from_: str,
        to: str,
        group_by: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> UsageCosts:
        """Get a customer's usage costs

        Plan feature.

        One metric's usage and cost per hour, day or month, split by an event property when asked,
        summed across the subscriptions billing it. Per-unit prices and rates by dimension cost
        exactly; a price depending on the whole period's usage gives what each bucket adds to it
        (`exact: false`). At most 93 days.

        :param metric: The metric, by code (or id).
        :param granularity: How long each bucket is.
        :param from_: The start, inclusive: a date or an RFC 3339 date-time.
        :param to: The end, exclusive; at most 93 days after `from`.
        :param group_by: An event property to split the usage by."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/usage/costs",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                query_params=serialize_query_params(
                    {
                        "metric": metric,
                        "granularity": granularity,
                        "from": from_,
                        "to": to,
                        "group_by": group_by,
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
        return decode_response(response, UsageCosts)

    async def list_for_subscription(
        self,
        id_or_external_id: str,
        *,
        metric: str,
        granularity: Granularity | GranularityLiteral | str,
        from_: str,
        to: str,
        group_by: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> UsageCosts:
        """Get a subscription's usage costs

        Plan feature.

        As a customer's, counting only the events the subscription bills (for a subscription for a
        resource, those attributed to it) and only its own billing periods. At most 93 days.

        :param metric: The metric, by code (or id).
        :param granularity: How long each bucket is.
        :param from_: The start, inclusive: a date or an RFC 3339 date-time.
        :param to: The end, exclusive; at most 93 days after `from`.
        :param group_by: An event property to split the usage by."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/subscriptions/{id_or_external_id}/usage/costs",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                query_params=serialize_query_params(
                    {
                        "metric": metric,
                        "granularity": granularity,
                        "from": from_,
                        "to": to,
                        "group_by": group_by,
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
        return decode_response(response, UsageCosts)


class AsyncUsageCostsApiWithRawResponse:
    """The methods of :class:`AsyncUsageCostsApi`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncUsageCostsApi) -> None:
        self.list_for_customer = async_to_raw_response_wrapper(
            resource.list_for_customer
        )
        self.list_for_subscription = async_to_raw_response_wrapper(
            resource.list_for_subscription
        )


class UsageCostsApi(ApiBaseSync):
    """Usage costs API."""

    @property
    def with_raw_response(self) -> UsageCostsApiWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return UsageCostsApiWithRawResponse(self)

    def list_for_customer(
        self,
        id_or_external_id: str,
        *,
        metric: str,
        granularity: Granularity | GranularityLiteral | str,
        from_: str,
        to: str,
        group_by: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> UsageCosts:
        """Get a customer's usage costs

        Plan feature.

        One metric's usage and cost per hour, day or month, split by an event property when asked,
        summed across the subscriptions billing it. Per-unit prices and rates by dimension cost
        exactly; a price depending on the whole period's usage gives what each bucket adds to it
        (`exact: false`). At most 93 days.

        :param metric: The metric, by code (or id).
        :param granularity: How long each bucket is.
        :param from_: The start, inclusive: a date or an RFC 3339 date-time.
        :param to: The end, exclusive; at most 93 days after `from`.
        :param group_by: An event property to split the usage by."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/usage/costs",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                query_params=serialize_query_params(
                    {
                        "metric": metric,
                        "granularity": granularity,
                        "from": from_,
                        "to": to,
                        "group_by": group_by,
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
        return decode_response(response, UsageCosts)

    def list_for_subscription(
        self,
        id_or_external_id: str,
        *,
        metric: str,
        granularity: Granularity | GranularityLiteral | str,
        from_: str,
        to: str,
        group_by: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> UsageCosts:
        """Get a subscription's usage costs

        Plan feature.

        As a customer's, counting only the events the subscription bills (for a subscription for a
        resource, those attributed to it) and only its own billing periods. At most 93 days.

        :param metric: The metric, by code (or id).
        :param granularity: How long each bucket is.
        :param from_: The start, inclusive: a date or an RFC 3339 date-time.
        :param to: The end, exclusive; at most 93 days after `from`.
        :param group_by: An event property to split the usage by."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/subscriptions/{id_or_external_id}/usage/costs",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                query_params=serialize_query_params(
                    {
                        "metric": metric,
                        "granularity": granularity,
                        "from": from_,
                        "to": to,
                        "group_by": group_by,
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
        return decode_response(response, UsageCosts)


class UsageCostsApiWithRawResponse:
    """The methods of :class:`UsageCostsApi`, returning an :class:`APIResponse`."""

    def __init__(self, resource: UsageCostsApi) -> None:
        self.list_for_customer = to_raw_response_wrapper(resource.list_for_customer)
        self.list_for_subscription = to_raw_response_wrapper(
            resource.list_for_subscription
        )
