# this file is @generated
import typing as t

from ..serialization import StrEnum


class ExpiryUnit(StrEnum):
    """What an expiry counts in: `days`, `months`, or `billing_period` (at the end of the period
    invoiced, without a `value`)."""

    DAYS = "days"
    MONTHS = "months"
    BILLING_PERIOD = "billing_period"


ExpiryUnitLiteral: t.TypeAlias = t.Literal["days", "months", "billing_period"]
"""The values of :class:`ExpiryUnit`, which arguments take as plain strings too."""
