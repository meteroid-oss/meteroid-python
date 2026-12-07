# this file is @generated
import typing as t

from ..serialization import StrEnum


class AtLimit(StrEnum):
    """What reaching a limit does. `deny`: a check past the limit plus `grace_percent` answers refused,
    advice your app enforces: usage it still sends is ingested and billed. `allow_and_bill`: never
    refused, and bills nothing itself: only a price on the metric does, from its own included units."""

    DENY = "deny"
    ALLOW_AND_BILL = "allow_and_bill"
    DENY_NEW = "deny_new"


AtLimitLiteral: t.TypeAlias = t.Literal["deny", "allow_and_bill", "deny_new"]
"""The values of :class:`AtLimit`, which arguments take as plain strings too."""
