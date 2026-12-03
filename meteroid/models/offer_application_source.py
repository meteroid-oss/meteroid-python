# this file is @generated
import typing as t

from ..serialization import StrEnum


class OfferApplicationSource(StrEnum):
    """How an offer came to a subscription."""

    PLAN = "PLAN"
    CATALOG = "CATALOG"
    COUPON = "COUPON"
    RETENTION = "RETENTION"
    QUOTE = "QUOTE"


OfferApplicationSourceLiteral: t.TypeAlias = t.Literal[
    "PLAN", "CATALOG", "COUPON", "RETENTION", "QUOTE"
]
"""The values of :class:`OfferApplicationSource`, which arguments take as plain strings too."""
