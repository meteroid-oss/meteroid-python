# this file is @generated
import typing as t

from ..serialization import StrEnum


class RolloutSalesLed(StrEnum):
    """Who decides for a sales-led subscription: `owner_review` (its account owner) or `automatic`."""

    OWNER_REVIEW = "owner_review"
    AUTOMATIC = "automatic"


RolloutSalesLedLiteral: t.TypeAlias = t.Literal["owner_review", "automatic"]
"""The values of :class:`RolloutSalesLed`, which arguments take as plain strings too."""
