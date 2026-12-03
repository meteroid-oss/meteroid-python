# this file is @generated
import typing as t

from ..serialization import StrEnum


class PolicyAtLimit(StrEnum):
    """`DENY`: a check past the limit plus `grace_pct` answers refused, advice your app enforces: usage
    it still sends is ingested and billed. `ALLOW_AND_BILL`: never refused, and bills nothing itself:
    only a price on the metric does, from its own included units. `DENY_NEW`: limits your app counts."""

    DENY = "DENY"
    ALLOW_AND_BILL = "ALLOW_AND_BILL"
    DENY_NEW = "DENY_NEW"


PolicyAtLimitLiteral: t.TypeAlias = t.Literal["DENY", "ALLOW_AND_BILL", "DENY_NEW"]
"""The values of :class:`PolicyAtLimit`, which arguments take as plain strings too."""
