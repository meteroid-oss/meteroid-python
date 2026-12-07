# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .offer_add_on_grant_input import OfferAddOnGrantInput, OfferAddOnGrantInputParam
from .offer_credit_grant_input import OfferCreditGrantInput, OfferCreditGrantInputParam
from .offer_discount_grant_input import (
    OfferDiscountGrantInput,
    OfferDiscountGrantInputParam,
)
from .offer_entitlement_grant_input import (
    OfferEntitlementGrantInput,
    OfferEntitlementGrantInputParam,
)

OfferGrantInput: t.TypeAlias = t.Annotated[
    OfferDiscountGrantInput
    | OfferCreditGrantInput
    | OfferEntitlementGrantInput
    | OfferAddOnGrantInput
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "discount": OfferDiscountGrantInput,
            "credit": OfferCreditGrantInput,
            "entitlement": OfferEntitlementGrantInput,
            "add_on": OfferAddOnGrantInput,
        },
    ),
]
"""A grant written: a `discount`, promotional `credit`, an `entitlement` or an `add_on`, naming
features and add-ons by code or id.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

OfferGrantInputParam: t.TypeAlias = (
    OfferDiscountGrantInputParam
    | OfferCreditGrantInputParam
    | OfferEntitlementGrantInputParam
    | OfferAddOnGrantInputParam
)
"""The JSON of a :data:`OfferGrantInput` variant as a dict, its `type` naming it: methods take either."""
