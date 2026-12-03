# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .attributed_to import AttributedTo, AttributedToParam
    from .metric_filter import MetricFilter, MetricFilterParam
    from .metric_segmentation_matrix import MetricSegmentationMatrix
    from .unit_conversion import UnitConversion, UnitConversionParam


@dataclasses.dataclass(kw_only=True)
class UpdateMetricRequest(BaseModel):
    """The `UpdateMetricRequest` object."""

    attributed_to: AttributedTo | AttributedToParam | None | Unset = UNSET
    """Absent = unchanged. Refused with 400 once a subscription for a resource prices the metric
    and is not terminated, or has an invoice that is not void, a draft included: create a new
    metric instead. Otherwise the customers' drafts are recomputed; finalized invoices stay."""

    description: str | None | Unset = UNSET

    filters: t.Sequence[MetricFilter | MetricFilterParam] | None | Unset = UNSET
    """Absent = leave filters untouched; present (even empty) = replace them."""

    name: str | None | Unset = UNSET

    segmentation_matrix: MetricSegmentationMatrix | None | Unset = UNSET

    unit_conversion: UnitConversion | UnitConversionParam | None | Unset = UNSET

    unit_plural: str | None | Unset = UNSET
    """What several units of the metric are called, e.g. `tokens`. See `unit_singular`."""

    unit_singular: str | None | Unset = UNSET
    """What one unit of the metric is called, e.g. `token`. Send `unit_singular` and
    `unit_plural` together; omit both to leave the label unchanged, or send both as empty
    strings to remove it. Trimmed; at most 32 characters."""

    usage_breakdown_key: str | None | Unset = UNSET
    """Omit to leave the breakdown key unchanged; send `null` to remove it."""


class UpdateMetricRequestParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateMetricRequest` as a dict, keyed by its JSON names: methods take either."""

    attributed_to: AttributedTo | AttributedToParam | None
    """Absent = unchanged. Refused with 400 once a subscription for a resource prices the metric
    and is not terminated, or has an invoice that is not void, a draft included: create a new
    metric instead. Otherwise the customers' drafts are recomputed; finalized invoices stay."""

    description: str | None

    filters: t.Sequence[MetricFilter | MetricFilterParam] | None
    """Absent = leave filters untouched; present (even empty) = replace them."""

    name: str | None

    segmentation_matrix: MetricSegmentationMatrix | None

    unit_conversion: UnitConversion | UnitConversionParam | None

    unit_plural: str | None
    """What several units of the metric are called, e.g. `tokens`. See `unit_singular`."""

    unit_singular: str | None
    """What one unit of the metric is called, e.g. `token`. Send `unit_singular` and
    `unit_plural` together; omit both to leave the label unchanged, or send both as empty
    strings to remove it. Trimmed; at most 32 characters."""

    usage_breakdown_key: str | None
    """Omit to leave the breakdown key unchanged; send `null` to remove it."""
