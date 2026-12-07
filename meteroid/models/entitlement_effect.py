# this file is @generated
import typing as t

from ..serialization import StrEnum


class EntitlementEffect(StrEnum):
    """How a row combines with the value of the owners before it: the feature's defaults, then the
    plan and its version, the subscription, its add-ons and the customer's overrides, in that
    order."""

    SET = "set"
    ADD = "add"
    RAISE_TO = "raise_to"
    CAP_AT = "cap_at"


EntitlementEffectLiteral: t.TypeAlias = t.Literal["set", "add", "raise_to", "cap_at"]
"""The values of :class:`EntitlementEffect`, which arguments take as plain strings too."""
