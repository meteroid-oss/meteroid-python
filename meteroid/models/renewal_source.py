# this file is @generated
import typing as t

from ..serialization import StrEnum


class RenewalSource(StrEnum):
    """What dates a renewal: the contract term, an annual or semiannual period, an end date, or a
    scheduled cancellation."""

    TERM = "term"
    PERIOD = "period"
    END_DATE = "end_date"
    CANCELLATION = "cancellation"


RenewalSourceLiteral: t.TypeAlias = t.Literal[
    "term", "period", "end_date", "cancellation"
]
"""The values of :class:`RenewalSource`, which arguments take as plain strings too."""
