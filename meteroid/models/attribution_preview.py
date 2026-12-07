# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class AttributionPreview(BaseModel):
    """Where the last 7 days of the metric's usage would go, summed over up to 20 customers with
    subscriptions for a resource (`sampled` when there are more): what each side's subscriptions
    bill, each reading the metric's aggregation over its own events."""

    _JSON_KEYS: t.ClassVar[t.Mapping[str, str]] = {
        "from_": "from",
    }

    additive: bool
    """The three quantities add up to the usage (a sum or count metric) and split it in shares.
    False for latest, max, min, mean and distinct count: each is what its subscriptions bill,
    and they don't add up to the usage."""

    customer_subscriptions: Decimal
    """Billed by the customer's own subscriptions."""

    draft_invoices: int
    """The draft invoices the change recomputes."""

    from_: datetime

    not_billed: Decimal
    """Billed by no subscription."""

    resource_subscriptions: Decimal
    """Billed by subscriptions for a resource."""

    sampled: bool

    sampled_customers: int

    until: datetime
