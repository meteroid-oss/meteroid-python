# this file is @generated
import typing as t

from ..serialization import StrEnum


class PlanType(StrEnum):
    """What kind of plan it is: `standard`, sold to anyone; `free`, subscribed without a payment
    method; `custom`, negotiated for one customer."""

    STANDARD = "standard"
    FREE = "free"
    CUSTOM = "custom"


PlanTypeLiteral: t.TypeAlias = t.Literal["standard", "free", "custom"]
"""The values of :class:`PlanType`, which arguments take as plain strings too."""
