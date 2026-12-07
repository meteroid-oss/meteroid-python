# this file is @generated
import typing as t

from ..serialization import StrEnum


class SpendLimitSetBy(StrEnum):
    """Who set the limit: you, or the customer (from the portal, or you on their behalf)."""

    TENANT = "tenant"
    CUSTOMER = "customer"


SpendLimitSetByLiteral: t.TypeAlias = t.Literal["tenant", "customer"]
"""The values of :class:`SpendLimitSetBy`, which arguments take as plain strings too."""
