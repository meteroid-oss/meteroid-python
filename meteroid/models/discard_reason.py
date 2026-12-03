# this file is @generated
import typing as t

from ..serialization import StrEnum


class DiscardReason(StrEnum):
    """The values of `DiscardReason`; others are kept as received."""

    REPLACED_BY_HIGHER_TIER = "REPLACED_BY_HIGHER_TIER"
    LOST_WITHIN_TIER = "LOST_WITHIN_TIER"
    NO_EFFECT = "NO_EFFECT"
    NO_BASE_ON_LEVEL = "NO_BASE_ON_LEVEL"
    EFFECT_NOT_ALLOWED = "EFFECT_NOT_ALLOWED"
    CONDITION_NOT_MET = "CONDITION_NOT_MET"
    NOT_IN_EFFECT = "NOT_IN_EFFECT"


DiscardReasonLiteral: t.TypeAlias = t.Literal[
    "REPLACED_BY_HIGHER_TIER",
    "LOST_WITHIN_TIER",
    "NO_EFFECT",
    "NO_BASE_ON_LEVEL",
    "EFFECT_NOT_ALLOWED",
    "CONDITION_NOT_MET",
    "NOT_IN_EFFECT",
]
"""The values of :class:`DiscardReason`, which arguments take as plain strings too."""
