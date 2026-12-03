# this file is @generated
import typing as t

from ..serialization import StrEnum


class WebhookOutSpendLimitSetBy(StrEnum):
    """Who set a spend limit: you, or the customer from the portal (or you on their behalf)."""

    TENANT = "tenant"
    CUSTOMER = "customer"


WebhookOutSpendLimitSetByLiteral: t.TypeAlias = t.Literal["tenant", "customer"]
"""The values of :class:`WebhookOutSpendLimitSetBy`, which arguments take as plain strings too."""
