# this file is @generated
import typing as t

from ..serialization import StrEnum


class Unmatched(StrEnum):
    """What happens to usage no rate matches: `hold` (the default), the invoice waits until the
    usage is rated; `ignore`, the usage is left unbilled."""

    HOLD = "hold"
    IGNORE = "ignore"


UnmatchedLiteral: t.TypeAlias = t.Literal["hold", "ignore"]
"""The values of :class:`Unmatched`, which arguments take as plain strings too."""
