# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .amounts_in import AmountsIn, AmountsInLiteral
    from .attributed_to import AttributedTo, AttributedToParam
    from .filter import Filter, FilterParam
    from .metric_measure import MetricMeasure, MetricMeasureLiteral
    from .unit_conversion import UnitConversion, UnitConversionParam


@dataclasses.dataclass(kw_only=True)
class UpdateMetric(BaseModel):
    """A merge patch. The code, event code, aggregation, group, family and product never change."""

    amounts_in: AmountsIn | AmountsInLiteral | str | None | Unset = UNSET
    """For a metric of money only; sent alone, the metric stays one of money."""

    attributed_to: AttributedTo | AttributedToParam | None | Unset = UNSET
    """Applies to the periods not yet finalized: their draft invoices are recomputed. Fixed
    once a subscription for a resource has invoiced the metric, refused while one is live."""

    breakdown_by: str | None | Unset = UNSET
    """The event property each invoice line is broken down by; `null` removes it. Refused
    (`403`) when usage breakdowns are not in the organization's plan."""

    description: str | None | Unset = UNSET

    filters: t.Sequence[Filter | FilterParam] | None | Unset = UNSET
    """Replaces every filter; `[]` removes them."""

    measures: MetricMeasure | MetricMeasureLiteral | str | None | Unset = UNSET
    """Applies to the periods not yet finalized, as `unit_conversion` does."""

    name: str | None | Unset = UNSET

    unit_conversion: UnitConversion | UnitConversionParam | None | Unset = UNSET
    """`null` removes it: usage is then priced as aggregated."""

    unit_plural: str | None | Unset = UNSET
    """Sent with `unit_singular`."""

    unit_singular: str | None | Unset = UNSET
    """Sent with `unit_plural`; both `null` remove the unit."""


class UpdateMetricParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateMetric` as a dict, keyed by its JSON names: methods take either."""

    amounts_in: AmountsIn | AmountsInLiteral | str | None
    """For a metric of money only; sent alone, the metric stays one of money."""

    attributed_to: AttributedTo | AttributedToParam | None
    """Applies to the periods not yet finalized: their draft invoices are recomputed. Fixed
    once a subscription for a resource has invoiced the metric, refused while one is live."""

    breakdown_by: str | None
    """The event property each invoice line is broken down by; `null` removes it. Refused
    (`403`) when usage breakdowns are not in the organization's plan."""

    description: str | None

    filters: t.Sequence[Filter | FilterParam] | None
    """Replaces every filter; `[]` removes them."""

    measures: MetricMeasure | MetricMeasureLiteral | str | None
    """Applies to the periods not yet finalized, as `unit_conversion` does."""

    name: str | None

    unit_conversion: UnitConversion | UnitConversionParam | None
    """`null` removes it: usage is then priced as aggregated."""

    unit_plural: str | None
    """Sent with `unit_singular`."""

    unit_singular: str | None
    """Sent with `unit_plural`; both `null` remove the unit."""
