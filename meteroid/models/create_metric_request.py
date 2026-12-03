# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .attributed_to import AttributedTo, AttributedToParam
    from .billing_metric_aggregate_enum import (
        BillingMetricAggregateEnum,
        BillingMetricAggregateEnumLiteral,
    )
    from .metric_filter import MetricFilter, MetricFilterParam
    from .metric_segmentation_matrix import MetricSegmentationMatrix
    from .product_family_id import ProductFamilyId
    from .product_id import ProductId
    from .unit_conversion import UnitConversion, UnitConversionParam


@dataclasses.dataclass(kw_only=True)
class CreateMetricRequest(BaseModel):
    """The `CreateMetricRequest` object."""

    aggregation_type: BillingMetricAggregateEnum | BillingMetricAggregateEnumLiteral

    code: str

    name: str

    product_family_id: ProductFamilyId

    aggregation_key: str | None | Unset = UNSET

    attributed_to: AttributedTo | AttributedToParam | None = None

    description: str | None | Unset = UNSET

    filters: t.Sequence[MetricFilter | MetricFilterParam] | None | Unset = UNSET
    """Pre-aggregation property filters. Optional and backward-compatible; omit for none."""

    product_id: ProductId | None | Unset = UNSET

    segmentation_matrix: MetricSegmentationMatrix | None | Unset = UNSET

    unit_conversion: UnitConversion | UnitConversionParam | None | Unset = UNSET

    unit_plural: str | None | Unset = UNSET
    """What several units of the metric are called, e.g. `tokens`. Set together with
    `unit_singular`. Trimmed; at most 32 characters."""

    unit_singular: str | None | Unset = UNSET
    """What one unit of the metric is called, e.g. `token`, used to label quantities and
    prices ("$12.00 per 1M tokens"). Set both `unit_singular` and `unit_plural`, or neither.
    Trimmed; at most 32 characters."""

    usage_breakdown_key: str | None | Unset = UNSET
    """Event property, e.g. `project_id`, that breaks each invoice line down by value. The line is
    still priced on its total usage, and each value shows its quantity and share of the amount."""

    usage_group_key: str | None | Unset = UNSET
    """Event property, e.g. `cluster_id`, whose values are billed as separate invoice lines, each
    priced on its own usage."""


class _CreateMetricRequestParamRequired(t.TypedDict):
    aggregation_type: BillingMetricAggregateEnum | BillingMetricAggregateEnumLiteral

    code: str

    name: str

    product_family_id: ProductFamilyId


class CreateMetricRequestParam(_CreateMetricRequestParamRequired, total=False):
    """The JSON of :class:`CreateMetricRequest` as a dict, keyed by its JSON names: methods take either."""

    aggregation_key: str | None

    attributed_to: AttributedTo | AttributedToParam

    description: str | None

    filters: t.Sequence[MetricFilter | MetricFilterParam] | None
    """Pre-aggregation property filters. Optional and backward-compatible; omit for none."""

    product_id: ProductId | None

    segmentation_matrix: MetricSegmentationMatrix | None

    unit_conversion: UnitConversion | UnitConversionParam | None

    unit_plural: str | None
    """What several units of the metric are called, e.g. `tokens`. Set together with
    `unit_singular`. Trimmed; at most 32 characters."""

    unit_singular: str | None
    """What one unit of the metric is called, e.g. `token`, used to label quantities and
    prices ("$12.00 per 1M tokens"). Set both `unit_singular` and `unit_plural`, or neither.
    Trimmed; at most 32 characters."""

    usage_breakdown_key: str | None
    """Event property, e.g. `project_id`, that breaks each invoice line down by value. The line is
    still priced on its total usage, and each value shows its quantity and share of the amount."""

    usage_group_key: str | None
    """Event property, e.g. `cluster_id`, whose values are billed as separate invoice lines, each
    priced on its own usage."""
