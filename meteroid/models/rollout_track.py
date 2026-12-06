# this file is @generated
import typing as t

from ..serialization import StrEnum


class RolloutTrack(StrEnum):
    """When it moves: `at_renewal`, `term_end` (a contract, by its renewal), `ramp` (half of each
    price change on a renewal, all of it on the next), `delayed` (over the shock line), `pay_less`."""

    AT_RENEWAL = "at_renewal"
    TERM_END = "term_end"
    RAMP = "ramp"
    DELAYED = "delayed"
    PAY_LESS = "pay_less"


RolloutTrackLiteral: t.TypeAlias = t.Literal[
    "at_renewal", "term_end", "ramp", "delayed", "pay_less"
]
"""The values of :class:`RolloutTrack`, which arguments take as plain strings too."""
