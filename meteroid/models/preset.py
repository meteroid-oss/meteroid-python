# this file is @generated
import typing as t

from ..serialization import StrEnum


class Preset(StrEnum):
    """Shorthand filling `quantity` and `timing`; an explicit one contradicting it is refused
    (`preset_conflict`). `flat_fee`, `seats` and `usage_levels` bill in advance, `usage` in
    arrears, `one_time` once; a `credit_pack`'s price buys its `grant`. In responses, a hint."""

    FLAT_FEE = "flat_fee"
    SEATS = "seats"
    USAGE = "usage"
    USAGE_LEVELS = "usage_levels"
    ONE_TIME = "one_time"
    CREDIT_PACK = "credit_pack"


PresetLiteral: t.TypeAlias = t.Literal[
    "flat_fee", "seats", "usage", "usage_levels", "one_time", "credit_pack"
]
"""The values of :class:`Preset`, which arguments take as plain strings too."""
