# this file is @generated
import typing as t

from ..serialization import StrEnum


class DiscardReason(StrEnum):
    """Why a row changed nothing."""

    REPLACED_BY_HIGHER_TIER = "replaced_by_higher_tier"
    LOST_WITHIN_TIER = "lost_within_tier"
    NO_EFFECT = "no_effect"
    NO_BASE_ON_LEVEL = "no_base_on_level"
    EFFECT_NOT_ALLOWED = "effect_not_allowed"
    CONDITION_NOT_MET = "condition_not_met"
    NOT_IN_EFFECT = "not_in_effect"


DiscardReasonLiteral: t.TypeAlias = t.Literal[
    "replaced_by_higher_tier",
    "lost_within_tier",
    "no_effect",
    "no_base_on_level",
    "effect_not_allowed",
    "condition_not_met",
    "not_in_effect",
]
"""The values of :class:`DiscardReason`, which arguments take as plain strings too."""
