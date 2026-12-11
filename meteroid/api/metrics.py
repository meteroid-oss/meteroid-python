# this file is @generated
"""Metrics API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    Aggregation,
    AggregationLiteral,
    AmountsIn,
    AmountsInLiteral,
    AttributedTo,
    AttributionPreview,
    CreateMetric,
    Filter,
    Metric,
    MetricList,
    MetricMeasure,
    MetricMeasureLiteral,
    Order,
    OrderLiteral,
    PreviewAttribution,
    UnitConversion,
    UpdateMetric,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncMetricsListPage,
    MetricsListPage,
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
    header_value,
    serialize_query_params,
)

if t.TYPE_CHECKING:
    from ..models import (
        AttributedToParam,
        FilterParam,
        UnitConversionParam,
    )


class AsyncMetrics(ApiBaseAsync):
    """Metrics API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncMetricsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncMetricsWithRawResponse(self)

    def list(
        self,
        *,
        family: str | None = None,
        include_archived: bool | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[Metric, AsyncMetricsListPage]:
        """List metrics

        The tenant's metrics newest first unless `order=asc`, paged by cursor; archived ones only with
        `include_archived`.

        :param family: Only the metrics of this family, by code or id.
        :param include_archived: Archived metrics too.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> MetricList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/metrics",
                    query_params=serialize_query_params(
                        {
                            "family": family,
                            "include_archived": include_archived,
                            "limit": limit,
                            "after": page_param,
                            "order": order,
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
            return decode_response(response, MetricList)

        paging = CursorPaging[MetricList, Metric](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(lambda: AsyncMetricsListPage._first(fetch, after, paging))

    async def create(
        self,
        *,
        aggregation: Aggregation | AggregationLiteral | str,
        name: str,
        aggregation_key: str | None | Unset = UNSET,
        amounts_in: AmountsIn | AmountsInLiteral | str | None | Unset = UNSET,
        attributed_to: AttributedTo | AttributedToParam | None | Unset = UNSET,
        breakdown_by: str | None | Unset = UNSET,
        code: str | None | Unset = UNSET,
        description: str | None | Unset = UNSET,
        event_code: str | None | Unset = UNSET,
        family: str | None | Unset = UNSET,
        filters: t.Sequence[Filter | FilterParam] | None = None,
        group_by: str | None | Unset = UNSET,
        measures: MetricMeasure | MetricMeasureLiteral | str | None | Unset = UNSET,
        product: str | None | Unset = UNSET,
        unit_conversion: UnitConversion | UnitConversionParam | None | Unset = UNSET,
        unit_plural: str | None | Unset = UNSET,
        unit_singular: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Metric:
        """Create a metric

        Answers the metric created. Its `code`, `event_code`, `aggregation`, `group_by`, family and
        product never change after. A taken `code` is refused (`409 code_taken`), as is a
        `breakdown_by` the organization's plan does not include (`403`).

        :param aggregation: Immutable.
        :param aggregation_key: The event property aggregated; required but for a count.
        :param amounts_in: For a metric of money only: `whole_units` when left out. A metric of money takes no `unit_conversion`.
        :param attributed_to: The customer's own subscriptions when left out.
        :param breakdown_by: The event property each invoice line is broken down by, still priced on its total; refused (`403`) when usage breakdowns are not in the organization's plan.
        :param code: Unique per tenant, immutable; the event code, made unique (`-2`, `-3`…), when left out.
        :param event_code: The code the usage events it reads carry, immutable; `code` when left out. Several metrics may read one. One of `code` and `event_code` is sent at least.
        :param family: The product family, by code or id; the default family when left out.
        :param filters: Only the events matching every one count; all of them when empty.
        :param group_by: The event property whose values are billed as lines of their own, each priced alone. Immutable.
        :param measures: `quantity` when left out.
        :param product: The product it measures, by code or id.
        :param unit_conversion: Usage divided by a factor and rounded before it is priced; none by default.
        :param unit_plural: What several units are called (`tokens`); sent with `unit_singular`.
        :param unit_singular: What one unit is called (`token`); sent with `unit_plural`.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/metrics",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateMetric(
                        aggregation=aggregation,
                        aggregation_key=aggregation_key,
                        amounts_in=amounts_in,
                        attributed_to=attributed_to,
                        breakdown_by=breakdown_by,
                        code=code,
                        description=description,
                        event_code=event_code,
                        family=family,
                        filters=filters,
                        group_by=group_by,
                        measures=measures,
                        name=name,
                        product=product,
                        unit_conversion=unit_conversion,
                        unit_plural=unit_plural,
                        unit_singular=unit_singular,
                    ),
                    CreateMetric,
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
        return decode_response(response, Metric)

    async def retrieve(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Metric:
        """Get a metric

        By id or code (its own, not its event code)."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/metrics/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Metric)

    async def update(
        self,
        id_or_code: str,
        *,
        amounts_in: AmountsIn | AmountsInLiteral | str | None | Unset = UNSET,
        attributed_to: AttributedTo | AttributedToParam | None | Unset = UNSET,
        breakdown_by: str | None | Unset = UNSET,
        description: str | None | Unset = UNSET,
        filters: t.Sequence[Filter | FilterParam] | None | Unset = UNSET,
        measures: MetricMeasure | MetricMeasureLiteral | str | None | Unset = UNSET,
        name: str | None | Unset = UNSET,
        unit_conversion: UnitConversion | UnitConversionParam | None | Unset = UNSET,
        unit_plural: str | None | Unset = UNSET,
        unit_singular: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Metric:
        """Update a metric

        A JSON merge patch. The code, event code, aggregation, group, family and product never change;
        the attribution changes the periods not yet finalized.

        :param amounts_in: For a metric of money only; sent alone, the metric stays one of money.
        :param attributed_to: Applies to the periods not yet finalized: their draft invoices are recomputed. Fixed once a subscription for a resource has invoiced the metric, refused while one is live.
        :param breakdown_by: The event property each invoice line is broken down by; `null` removes it. Refused (`403`) when usage breakdowns are not in the organization's plan.
        :param filters: Replaces every filter; `[]` removes them.
        :param measures: Applies to the periods not yet finalized, as `unit_conversion` does.
        :param unit_conversion: `null` removes it: usage is then priced as aggregated.
        :param unit_plural: Sent with `unit_singular`.
        :param unit_singular: Sent with `unit_plural`; both `null` remove the unit."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/metrics/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateMetric(
                        amounts_in=amounts_in,
                        attributed_to=attributed_to,
                        breakdown_by=breakdown_by,
                        description=description,
                        filters=filters,
                        measures=measures,
                        name=name,
                        unit_conversion=unit_conversion,
                        unit_plural=unit_plural,
                        unit_singular=unit_singular,
                    ),
                    UpdateMetric,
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
        return decode_response(response, Metric)

    async def archive(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Metric:
        """Archive a metric

        Its code stays taken. Archiving an archived metric changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/metrics/{id_or_code}/archive",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Metric)

    async def preview_attribution(
        self,
        id_or_code: str,
        *,
        attributed_to: AttributedTo | AttributedToParam,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AttributionPreview:
        """Preview a metric's attribution

        Where the last 7 days of its usage would go under `attributed_to`, sampled over 20 customers
        with subscriptions for a resource, and the draft invoices the change would recompute. Nothing
        is written."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/metrics/{id_or_code}/attribution/preview",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    PreviewAttribution(
                        attributed_to=attributed_to,
                    ),
                    PreviewAttribution,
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
        return decode_response(response, AttributionPreview)

    async def unarchive(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Metric:
        """Unarchive a metric

        Puts it back on the catalog for new uses. Unarchiving a live metric changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/metrics/{id_or_code}/unarchive",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Metric)


class AsyncMetricsWithRawResponse:
    """The methods of :class:`AsyncMetrics`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncMetrics) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.archive = async_to_raw_response_wrapper(resource.archive)
        self.preview_attribution = async_to_raw_response_wrapper(
            resource.preview_attribution
        )
        self.unarchive = async_to_raw_response_wrapper(resource.unarchive)


class Metrics(ApiBaseSync):
    """Metrics API."""

    @property
    def with_raw_response(self) -> MetricsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return MetricsWithRawResponse(self)

    def list(
        self,
        *,
        family: str | None = None,
        include_archived: bool | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> MetricsListPage:
        """List metrics

        The tenant's metrics newest first unless `order=asc`, paged by cursor; archived ones only with
        `include_archived`.

        :param family: Only the metrics of this family, by code or id.
        :param include_archived: Archived metrics too.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> MetricList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/metrics",
                    query_params=serialize_query_params(
                        {
                            "family": family,
                            "include_archived": include_archived,
                            "limit": limit,
                            "after": page_param,
                            "order": order,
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
            return decode_response(response, MetricList)

        paging = CursorPaging[MetricList, Metric](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return MetricsListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        aggregation: Aggregation | AggregationLiteral | str,
        name: str,
        aggregation_key: str | None | Unset = UNSET,
        amounts_in: AmountsIn | AmountsInLiteral | str | None | Unset = UNSET,
        attributed_to: AttributedTo | AttributedToParam | None | Unset = UNSET,
        breakdown_by: str | None | Unset = UNSET,
        code: str | None | Unset = UNSET,
        description: str | None | Unset = UNSET,
        event_code: str | None | Unset = UNSET,
        family: str | None | Unset = UNSET,
        filters: t.Sequence[Filter | FilterParam] | None = None,
        group_by: str | None | Unset = UNSET,
        measures: MetricMeasure | MetricMeasureLiteral | str | None | Unset = UNSET,
        product: str | None | Unset = UNSET,
        unit_conversion: UnitConversion | UnitConversionParam | None | Unset = UNSET,
        unit_plural: str | None | Unset = UNSET,
        unit_singular: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Metric:
        """Create a metric

        Answers the metric created. Its `code`, `event_code`, `aggregation`, `group_by`, family and
        product never change after. A taken `code` is refused (`409 code_taken`), as is a
        `breakdown_by` the organization's plan does not include (`403`).

        :param aggregation: Immutable.
        :param aggregation_key: The event property aggregated; required but for a count.
        :param amounts_in: For a metric of money only: `whole_units` when left out. A metric of money takes no `unit_conversion`.
        :param attributed_to: The customer's own subscriptions when left out.
        :param breakdown_by: The event property each invoice line is broken down by, still priced on its total; refused (`403`) when usage breakdowns are not in the organization's plan.
        :param code: Unique per tenant, immutable; the event code, made unique (`-2`, `-3`…), when left out.
        :param event_code: The code the usage events it reads carry, immutable; `code` when left out. Several metrics may read one. One of `code` and `event_code` is sent at least.
        :param family: The product family, by code or id; the default family when left out.
        :param filters: Only the events matching every one count; all of them when empty.
        :param group_by: The event property whose values are billed as lines of their own, each priced alone. Immutable.
        :param measures: `quantity` when left out.
        :param product: The product it measures, by code or id.
        :param unit_conversion: Usage divided by a factor and rounded before it is priced; none by default.
        :param unit_plural: What several units are called (`tokens`); sent with `unit_singular`.
        :param unit_singular: What one unit is called (`token`); sent with `unit_plural`.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/metrics",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateMetric(
                        aggregation=aggregation,
                        aggregation_key=aggregation_key,
                        amounts_in=amounts_in,
                        attributed_to=attributed_to,
                        breakdown_by=breakdown_by,
                        code=code,
                        description=description,
                        event_code=event_code,
                        family=family,
                        filters=filters,
                        group_by=group_by,
                        measures=measures,
                        name=name,
                        product=product,
                        unit_conversion=unit_conversion,
                        unit_plural=unit_plural,
                        unit_singular=unit_singular,
                    ),
                    CreateMetric,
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
        return decode_response(response, Metric)

    def retrieve(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Metric:
        """Get a metric

        By id or code (its own, not its event code)."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/metrics/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Metric)

    def update(
        self,
        id_or_code: str,
        *,
        amounts_in: AmountsIn | AmountsInLiteral | str | None | Unset = UNSET,
        attributed_to: AttributedTo | AttributedToParam | None | Unset = UNSET,
        breakdown_by: str | None | Unset = UNSET,
        description: str | None | Unset = UNSET,
        filters: t.Sequence[Filter | FilterParam] | None | Unset = UNSET,
        measures: MetricMeasure | MetricMeasureLiteral | str | None | Unset = UNSET,
        name: str | None | Unset = UNSET,
        unit_conversion: UnitConversion | UnitConversionParam | None | Unset = UNSET,
        unit_plural: str | None | Unset = UNSET,
        unit_singular: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Metric:
        """Update a metric

        A JSON merge patch. The code, event code, aggregation, group, family and product never change;
        the attribution changes the periods not yet finalized.

        :param amounts_in: For a metric of money only; sent alone, the metric stays one of money.
        :param attributed_to: Applies to the periods not yet finalized: their draft invoices are recomputed. Fixed once a subscription for a resource has invoiced the metric, refused while one is live.
        :param breakdown_by: The event property each invoice line is broken down by; `null` removes it. Refused (`403`) when usage breakdowns are not in the organization's plan.
        :param filters: Replaces every filter; `[]` removes them.
        :param measures: Applies to the periods not yet finalized, as `unit_conversion` does.
        :param unit_conversion: `null` removes it: usage is then priced as aggregated.
        :param unit_plural: Sent with `unit_singular`.
        :param unit_singular: Sent with `unit_plural`; both `null` remove the unit."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/metrics/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateMetric(
                        amounts_in=amounts_in,
                        attributed_to=attributed_to,
                        breakdown_by=breakdown_by,
                        description=description,
                        filters=filters,
                        measures=measures,
                        name=name,
                        unit_conversion=unit_conversion,
                        unit_plural=unit_plural,
                        unit_singular=unit_singular,
                    ),
                    UpdateMetric,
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
        return decode_response(response, Metric)

    def archive(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Metric:
        """Archive a metric

        Its code stays taken. Archiving an archived metric changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/metrics/{id_or_code}/archive",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Metric)

    def preview_attribution(
        self,
        id_or_code: str,
        *,
        attributed_to: AttributedTo | AttributedToParam,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AttributionPreview:
        """Preview a metric's attribution

        Where the last 7 days of its usage would go under `attributed_to`, sampled over 20 customers
        with subscriptions for a resource, and the draft invoices the change would recompute. Nothing
        is written."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/metrics/{id_or_code}/attribution/preview",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    PreviewAttribution(
                        attributed_to=attributed_to,
                    ),
                    PreviewAttribution,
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
        return decode_response(response, AttributionPreview)

    def unarchive(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Metric:
        """Unarchive a metric

        Puts it back on the catalog for new uses. Unarchiving a live metric changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/metrics/{id_or_code}/unarchive",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Metric)


class MetricsWithRawResponse:
    """The methods of :class:`Metrics`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Metrics) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.archive = to_raw_response_wrapper(resource.archive)
        self.preview_attribution = to_raw_response_wrapper(resource.preview_attribution)
        self.unarchive = to_raw_response_wrapper(resource.unarchive)
