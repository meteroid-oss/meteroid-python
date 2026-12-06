# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .subscription_add_on_grant import SubscriptionAddOnGrant
from .subscription_credit_grant import SubscriptionCreditGrant
from .subscription_discount_grant import SubscriptionDiscountGrant
from .subscription_entitlement_grant import SubscriptionEntitlementGrant

SubscriptionGrant: t.TypeAlias = t.Annotated[
    SubscriptionDiscountGrant
    | SubscriptionCreditGrant
    | SubscriptionEntitlementGrant
    | SubscriptionAddOnGrant
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "discount": SubscriptionDiscountGrant,
            "credit": SubscriptionCreditGrant,
            "entitlement": SubscriptionEntitlementGrant,
            "add_on": SubscriptionAddOnGrant,
        },
    ),
]
"""A grant of an offer applied to the subscription: what it gives (as its offer's grant), its
dates there, where it came from and the row it wrote.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""
