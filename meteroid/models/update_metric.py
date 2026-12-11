# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .attributed_to import AttributedTo, AttributedToParam
    from .filter import Filter, FilterParam
    from .unit_conversion import UnitConversion, UnitConversionParam


@dataclasses.dataclass(kw_only=True)
class UpdateMetric(BaseModel):
    """A merge patch. The code, event code, aggregation, group, family and product never change."""

    attributed_to: AttributedTo | AttributedToParam | None | Unset = UNSET
    """Applies to the periods not yet finalized: their draft invoices are recomputed. Fixed
    once a subscription for a resource has invoiced the metric, refused while one is live."""

    breakdown_by: str | None | Unset = UNSET
    """The event property each invoice line is broken down by; `null` removes it. Refused
    (`403`) when usage breakdowns are not in the organization's plan."""

    counts_money: bool | None | Unset = UNSET
    """Refused while a percentage or a price from events bills the metric."""

    description: str | None | Unset = UNSET

    filters: t.Sequence[Filter | FilterParam] | None | Unset = UNSET
    """Replaces every filter; `[]` removes them."""

    name: str | None | Unset = UNSET

    unit_conversion: UnitConversion | UnitConversionParam | None | Unset = UNSET
    """`null` removes it: usage is then priced as aggregated."""

    unit_plural: str | None | Unset = UNSET
    """Sent with `unit_singular`."""

    unit_singular: str | None | Unset = UNSET
    """Sent with `unit_plural`; both `null` remove the unit."""


class UpdateMetricParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateMetric` as a dict, keyed by its JSON names: methods take either."""

    attributed_to: AttributedTo | AttributedToParam | None
    """Applies to the periods not yet finalized: their draft invoices are recomputed. Fixed
    once a subscription for a resource has invoiced the metric, refused while one is live."""

    breakdown_by: str | None
    """The event property each invoice line is broken down by; `null` removes it. Refused
    (`403`) when usage breakdowns are not in the organization's plan."""

    counts_money: bool | None
    """Refused while a percentage or a price from events bills the metric."""

    description: str | None

    filters: t.Sequence[Filter | FilterParam] | None
    """Replaces every filter; `[]` removes them."""

    name: str | None

    unit_conversion: UnitConversion | UnitConversionParam | None
    """`null` removes it: usage is then priced as aggregated."""

    unit_plural: str | None
    """Sent with `unit_singular`."""

    unit_singular: str | None
    """Sent with `unit_plural`; both `null` remove the unit."""
