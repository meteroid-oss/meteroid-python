# this file is @generated
import typing as t

from ..serialization import StrEnum


class CheckoutKind(StrEnum):
    """What the checkout buys: `self_serve` a new subscription, created when it is paid
    (`POST /checkout-sessions`); `subscription_activation` the activation of a subscription
    waiting for its checkout; `plan_change` a plan change of a subscription, from the customer
    portal or a plan change asking `checkout`; `add_on_purchase` an add-on bought for a
    subscription, from the customer portal."""

    SELF_SERVE = "self_serve"
    SUBSCRIPTION_ACTIVATION = "subscription_activation"
    PLAN_CHANGE = "plan_change"
    ADD_ON_PURCHASE = "add_on_purchase"


CheckoutKindLiteral: t.TypeAlias = t.Literal[
    "self_serve", "subscription_activation", "plan_change", "add_on_purchase"
]
"""The values of :class:`CheckoutKind`, which arguments take as plain strings too."""
