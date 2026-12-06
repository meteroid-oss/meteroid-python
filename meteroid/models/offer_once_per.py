# this file is @generated
import typing as t

from ..serialization import StrEnum


class OfferOncePer(StrEnum):
    """Whom an offer is given once: once per `offer`, per `plan`, per `product_family` (a customer's
    subscriptions to any plan of the family), or `unlimited`."""

    OFFER = "offer"
    PLAN = "plan"
    PRODUCT_FAMILY = "product_family"
    UNLIMITED = "unlimited"


OfferOncePerLiteral: t.TypeAlias = t.Literal[
    "offer", "plan", "product_family", "unlimited"
]
"""The values of :class:`OfferOncePer`, which arguments take as plain strings too."""
