# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .customer_attribution import CustomerAttribution, CustomerAttributionParam
from .resource_type_attribution import (
    ResourceTypeAttribution,
    ResourceTypeAttributionParam,
)

AttributedTo: t.TypeAlias = t.Annotated[
    CustomerAttribution | ResourceTypeAttribution | UnknownVariant,
    Discriminator(
        "type",
        {
            "customer": CustomerAttribution,
            "resource_type": ResourceTypeAttribution,
        },
    ),
]
"""Whose subscriptions bill the metric's events. `customer`: the customer's own. `resource_type`:
the subscriptions of the resource whose key the event carries (`property`, else the type's
keys, canonical first); an event naming no subscribed resource goes to the customer's own.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

AttributedToParam: t.TypeAlias = CustomerAttributionParam | ResourceTypeAttributionParam
"""The JSON of a :data:`AttributedTo` variant as a dict, its `type` naming it: methods take either."""
