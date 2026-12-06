# this file is @generated
import typing as t

from ..serialization import StrEnum


class LineKind(StrEnum):
    """What a line bills: `charge`, what a charge billed; `minimum_shortfall`, what brings the
    period up to the subscription's minimum; `credit`, credit sold, which paying the document
    funds."""

    CHARGE = "charge"
    MINIMUM_SHORTFALL = "minimum_shortfall"
    CREDIT = "credit"


LineKindLiteral: t.TypeAlias = t.Literal["charge", "minimum_shortfall", "credit"]
"""The values of :class:`LineKind`, which arguments take as plain strings too."""
