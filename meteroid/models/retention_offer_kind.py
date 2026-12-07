# this file is @generated
import typing as t

from ..serialization import StrEnum


class RetentionOfferKind(StrEnum):
    """The values of `RetentionOfferKind`; others are kept as received."""

    COUPON = "coupon"
    PLAN_CHANGE = "plan_change"
    CONTACT = "contact"
    CATALOG_OFFER = "catalog_offer"


RetentionOfferKindLiteral: t.TypeAlias = t.Literal[
    "coupon", "plan_change", "contact", "catalog_offer"
]
"""The values of :class:`RetentionOfferKind`, which arguments take as plain strings too."""
