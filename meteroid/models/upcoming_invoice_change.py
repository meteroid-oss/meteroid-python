# this file is @generated
import typing as t

from ..serialization import StrEnum


class UpcomingInvoiceChange(StrEnum):
    """What the next invoice settles besides renewing the period: `ends`, the subscription's final
    invoice (cancelled, or reaching its end date); `plan_change`, a scheduled plan change takes
    effect on its date; `amendment`, a scheduled amendment does."""

    ENDS = "ends"
    PLAN_CHANGE = "plan_change"
    AMENDMENT = "amendment"


UpcomingInvoiceChangeLiteral: t.TypeAlias = t.Literal[
    "ends", "plan_change", "amendment"
]
"""The values of :class:`UpcomingInvoiceChange`, which arguments take as plain strings too."""
