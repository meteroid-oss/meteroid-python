# this file is @generated
import typing as t

from ..serialization import StrEnum


class RetentionOfferKindInput(StrEnum):
    """What a customer leaving is offered to stay: `coupon`, a discount; `plan_change`, another plan;
    `catalog_offer`, an offer of the catalog; `contact`, a call from the team."""

    COUPON = "coupon"
    PLAN_CHANGE = "plan_change"
    CONTACT = "contact"
    CATALOG_OFFER = "catalog_offer"


RetentionOfferKindInputLiteral: t.TypeAlias = t.Literal[
    "coupon", "plan_change", "contact", "catalog_offer"
]
"""The values of :class:`RetentionOfferKindInput`, which arguments take as plain strings too."""
