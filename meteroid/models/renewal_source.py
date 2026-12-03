# this file is @generated
import typing as t

from ..serialization import StrEnum


class RenewalSource(StrEnum):
    """What dates the renewal: the contract term, an annual or semiannual period, an end date, or a
    scheduled cancellation."""

    TERM = "TERM"
    PERIOD = "PERIOD"
    END_DATE = "END_DATE"
    CANCELLATION = "CANCELLATION"


RenewalSourceLiteral: t.TypeAlias = t.Literal[
    "TERM", "PERIOD", "END_DATE", "CANCELLATION"
]
"""The values of :class:`RenewalSource`, which arguments take as plain strings too."""
