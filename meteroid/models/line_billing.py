# this file is @generated
import typing as t

from ..serialization import StrEnum


class LineBilling(StrEnum):
    """How the charge a line bills recurs: `recurring`, a fee every period (a rate, seats, a
    usage level's fee); `usage`, what the period's usage billed (a level's overage); `one_time`,
    billed once."""

    RECURRING = "recurring"
    USAGE = "usage"
    ONE_TIME = "one_time"


LineBillingLiteral: t.TypeAlias = t.Literal["recurring", "usage", "one_time"]
"""The values of :class:`LineBilling`, which arguments take as plain strings too."""
