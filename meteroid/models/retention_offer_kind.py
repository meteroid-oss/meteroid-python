# this file is @generated
import typing as t

from ..serialization import StrEnum


class RetentionOfferKind(StrEnum):
    """The values of `RetentionOfferKind`; others are kept as received."""

    COUPON = "COUPON"
    PLAN_CHANGE = "PLAN_CHANGE"
    CONTACT = "CONTACT"
    CATALOG_OFFER = "CATALOG_OFFER"


RetentionOfferKindLiteral: t.TypeAlias = t.Literal[
    "COUPON", "PLAN_CHANGE", "CONTACT", "CATALOG_OFFER"
]
"""The values of :class:`RetentionOfferKind`, which arguments take as plain strings too."""
