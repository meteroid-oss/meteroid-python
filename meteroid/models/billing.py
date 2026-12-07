# this file is @generated
import typing as t

from ..serialization import StrEnum


class Billing(StrEnum):
    """When in its period a charge bills: `advance`, at the start of the period it pays for;
    `arrears`, at the end, for what it used."""

    ADVANCE = "advance"
    ARREARS = "arrears"


BillingLiteral: t.TypeAlias = t.Literal["advance", "arrears"]
"""The values of :class:`Billing`, which arguments take as plain strings too."""
