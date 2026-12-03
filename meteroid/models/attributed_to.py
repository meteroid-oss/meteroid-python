# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .attributed_to_customer_variant import (
    AttributedToCustomerVariant,
    AttributedToCustomerVariantParam,
)
from .attributed_to_type_variant import (
    AttributedToTypeVariant,
    AttributedToTypeVariantParam,
)

AttributedTo: t.TypeAlias = t.Annotated[
    AttributedToCustomerVariant | AttributedToTypeVariant | UnknownVariant,
    Discriminator(
        "kind",
        {
            "customer": AttributedToCustomerVariant,
            "type": AttributedToTypeVariant,
        },
    ),
]
"""`customer`: the customer's own subscriptions bill every event. `type`: the subscriptions of the
resource whose key the event carries (`property`, else the type's keys, canonical first) bill
it; events naming no subscribed resource go to the customer's own subscriptions.

Told apart by `kind`; a variant this SDK version does not know is an `UnknownVariant`."""

AttributedToParam: t.TypeAlias = (
    AttributedToCustomerVariantParam | AttributedToTypeVariantParam
)
"""The JSON of a :data:`AttributedTo` variant as a dict, its `kind` naming it: methods take either."""
