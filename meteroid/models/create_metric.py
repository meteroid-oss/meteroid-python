# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .aggregation import Aggregation, AggregationLiteral
    from .attributed_to import AttributedTo, AttributedToParam
    from .filter import Filter, FilterParam
    from .unit_conversion import UnitConversion, UnitConversionParam


@dataclasses.dataclass(kw_only=True)
class CreateMetric(BaseModel):
    """A metric to create."""

    aggregation: Aggregation | AggregationLiteral | str
    """Immutable."""

    name: str

    aggregation_key: str | None | Unset = UNSET
    """The event property aggregated; required but for a count."""

    attributed_to: AttributedTo | AttributedToParam | None | Unset = UNSET
    """The customer's own subscriptions when left out."""

    breakdown_by: str | None | Unset = UNSET
    """The event property each invoice line is broken down by, still priced on its total; refused
    (`403`) when usage breakdowns are not in the organization's plan."""

    code: str | None | Unset = UNSET
    """Unique per tenant, immutable; the event code, made unique (`-2`, `-3`…), when left out."""

    counts_money: bool | None = None
    """Its usage is an amount of money in the subscription's currency: in whole units, or in
    cents with a unit conversion factor of 100. Required to bill it as a percentage."""

    description: str | None | Unset = UNSET

    event_code: str | None | Unset = UNSET
    """The code the usage events it reads carry, immutable; `code` when left out. Several metrics
    may read one. One of `code` and `event_code` is sent at least."""

    family: str | None | Unset = UNSET
    """The product family, by code or id; the default family when left out."""

    filters: t.Sequence[Filter | FilterParam] | None = None
    """Only the events matching every one count; all of them when empty."""

    group_by: str | None | Unset = UNSET
    """The event property whose values are billed as lines of their own, each priced alone.
    Immutable."""

    product: str | None | Unset = UNSET
    """The product it measures, by code or id."""

    unit_conversion: UnitConversion | UnitConversionParam | None | Unset = UNSET
    """Usage divided by a factor and rounded before it is priced; none by default."""

    unit_plural: str | None | Unset = UNSET
    """What several units are called (`tokens`); sent with `unit_singular`."""

    unit_singular: str | None | Unset = UNSET
    """What one unit is called (`token`); sent with `unit_plural`."""


class _CreateMetricParamRequired(t.TypedDict):
    aggregation: Aggregation | AggregationLiteral | str
    """Immutable."""

    name: str


class CreateMetricParam(_CreateMetricParamRequired, total=False):
    """The JSON of :class:`CreateMetric` as a dict, keyed by its JSON names: methods take either."""

    aggregation_key: str | None
    """The event property aggregated; required but for a count."""

    attributed_to: AttributedTo | AttributedToParam | None
    """The customer's own subscriptions when left out."""

    breakdown_by: str | None
    """The event property each invoice line is broken down by, still priced on its total; refused
    (`403`) when usage breakdowns are not in the organization's plan."""

    code: str | None
    """Unique per tenant, immutable; the event code, made unique (`-2`, `-3`…), when left out."""

    counts_money: bool
    """Its usage is an amount of money in the subscription's currency: in whole units, or in
    cents with a unit conversion factor of 100. Required to bill it as a percentage."""

    description: str | None

    event_code: str | None
    """The code the usage events it reads carry, immutable; `code` when left out. Several metrics
    may read one. One of `code` and `event_code` is sent at least."""

    family: str | None
    """The product family, by code or id; the default family when left out."""

    filters: t.Sequence[Filter | FilterParam]
    """Only the events matching every one count; all of them when empty."""

    group_by: str | None
    """The event property whose values are billed as lines of their own, each priced alone.
    Immutable."""

    product: str | None
    """The product it measures, by code or id."""

    unit_conversion: UnitConversion | UnitConversionParam | None
    """Usage divided by a factor and rounded before it is priced; none by default."""

    unit_plural: str | None
    """What several units are called (`tokens`); sent with `unit_singular`."""

    unit_singular: str | None
    """What one unit is called (`token`); sent with `unit_plural`."""
