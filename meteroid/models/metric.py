# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .aggregation import Aggregation
    from .attributed_to import AttributedTo
    from .billable_metric_id import BillableMetricId
    from .filter import Filter
    from .product_family_ref import ProductFamilyRef
    from .product_ref import ProductRef
    from .unit_conversion import UnitConversion


@dataclasses.dataclass(kw_only=True)
class Metric(BaseModel):
    """What usage is measured by: the usage events carrying `event_code`, filtered, then aggregated
    per period."""

    aggregation: Aggregation

    archived: bool
    """Archived: off the catalog for new uses; what already names it keeps billing."""

    attributed_to: AttributedTo
    """Whose subscriptions bill its events."""

    code: str
    """Unique per tenant, immutable: what paths and references name the metric by."""

    counts_money: bool
    """Its usage is an amount of money in the subscription's currency: in whole units, or in
    cents with a unit conversion factor of 100. Required to bill it as a percentage."""

    created_at: datetime

    event_code: str
    """The code the usage events it reads carry; several metrics may read one."""

    family: ProductFamilyRef

    filters: list[Filter]
    """Only the events matching every one count; empty counts them all."""

    id: BillableMetricId

    name: str

    aggregation_key: str | None = None
    """The event property aggregated, for all but a count."""

    breakdown_by: str | None = None
    """The event property each invoice line is broken down by, still priced on its total."""

    description: str | None = None

    group_by: str | None = None
    """The event property whose values are billed as lines of their own, each priced alone."""

    product: ProductRef | None = None
    """The product it measures."""

    unit_conversion: UnitConversion | None = None
    """How usage is scaled before it is priced; absent when it is priced as aggregated."""

    unit_plural: str | None = None
    """What several units are called (`tokens`); absent without a unit."""

    unit_singular: str | None = None
    """What one unit is called (`token`); absent without a unit."""
