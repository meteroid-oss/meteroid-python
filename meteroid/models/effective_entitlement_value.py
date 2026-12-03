# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .app_counted_effective_entitlement_value import AppCountedEffectiveEntitlementValue
from .boolean_effective_entitlement_value import BooleanEffectiveEntitlementValue
from .config_effective_entitlement_value import ConfigEffectiveEntitlementValue
from .credit_balance_effective_entitlement_value import (
    CreditBalanceEffectiveEntitlementValue,
)
from .metered_effective_entitlement_value import MeteredEffectiveEntitlementValue
from .not_entitled_effective_entitlement_value import (
    NotEntitledEffectiveEntitlementValue,
)

EffectiveEntitlementValue: t.TypeAlias = t.Annotated[
    BooleanEffectiveEntitlementValue
    | MeteredEffectiveEntitlementValue
    | ConfigEffectiveEntitlementValue
    | AppCountedEffectiveEntitlementValue
    | CreditBalanceEffectiveEntitlementValue
    | NotEntitledEffectiveEntitlementValue
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "BOOLEAN": BooleanEffectiveEntitlementValue,
            "METERED": MeteredEffectiveEntitlementValue,
            "CONFIG": ConfigEffectiveEntitlementValue,
            "APP_COUNTED": AppCountedEffectiveEntitlementValue,
            "CREDIT_BALANCE": CreditBalanceEffectiveEntitlementValue,
            "NOT_ENTITLED": NotEntitledEffectiveEntitlementValue,
        },
    ),
]
"""SDKs that predate a variant read it as an unknown value rather than failing the response.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""
