# this file is @generated
import typing as t

from ..serialization import StrEnum


class ExtraKind(StrEnum):
    """What an item of a card prices: `base`, the fixed fees billed on the card's period, summed;
    `per_seat`, per seat of a managed quantity; `usage`, metered usage; `one_time`, a fee billed
    once; `credit_pack`, a pack of credit; `recurring`, a fixed fee billed on its own period."""

    BASE = "base"
    PER_SEAT = "per_seat"
    USAGE = "usage"
    ONE_TIME = "one_time"
    CREDIT_PACK = "credit_pack"
    RECURRING = "recurring"


ExtraKindLiteral: t.TypeAlias = t.Literal[
    "base", "per_seat", "usage", "one_time", "credit_pack", "recurring"
]
"""The values of :class:`ExtraKind`, which arguments take as plain strings too."""
