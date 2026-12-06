# this file is @generated
import typing as t

from ..serialization import StrEnum


class OfferGrantSourceType(StrEnum):
    """How an offer came to the subscription: `plan` its plan's start offer; `catalog` a catalog
    offer named for it; `coupon` a coupon's code; `retention` the cancel flow; `quote` the quote
    it was converted from."""

    PLAN = "plan"
    CATALOG = "catalog"
    COUPON = "coupon"
    RETENTION = "retention"
    QUOTE = "quote"
    PHASE = "phase"


OfferGrantSourceTypeLiteral: t.TypeAlias = t.Literal[
    "plan", "catalog", "coupon", "retention", "quote", "phase"
]
"""The values of :class:`OfferGrantSourceType`, which arguments take as plain strings too."""
