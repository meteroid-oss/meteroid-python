# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .offer_add_on_grant import OfferAddOnGrant
from .offer_credit_grant import OfferCreditGrant
from .offer_discount_grant import OfferDiscountGrant
from .offer_entitlement_grant import OfferEntitlementGrant

OfferGrant: t.TypeAlias = t.Annotated[
    OfferDiscountGrant
    | OfferCreditGrant
    | OfferEntitlementGrant
    | OfferAddOnGrant
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "discount": OfferDiscountGrant,
            "credit": OfferCreditGrant,
            "entitlement": OfferEntitlementGrant,
            "add_on": OfferAddOnGrant,
        },
    ),
]
"""What an offer gives, for a window: a `discount`, promotional `credit`, an `entitlement` or an
`add_on`.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""
