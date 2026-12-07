# this file is @generated
import typing as t

from ..serialization import StrEnum


class InvoiceType(StrEnum):
    """Why an invoice was issued: `recurring`, a period of a subscription; `one_off`, by hand or
    for a purchase; `adjustment`, what a subscription change billed at once (prorated seats, a
    plan or level change…); `usage_threshold`, usage billed early, past its threshold; `final`,
    what a subscription ended at once consumed after its period's own invoice."""

    RECURRING = "recurring"
    ONE_OFF = "one_off"
    ADJUSTMENT = "adjustment"
    USAGE_THRESHOLD = "usage_threshold"
    FINAL = "final"


InvoiceTypeLiteral: t.TypeAlias = t.Literal[
    "recurring", "one_off", "adjustment", "usage_threshold", "final"
]
"""The values of :class:`InvoiceType`, which arguments take as plain strings too."""
