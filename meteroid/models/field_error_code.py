# this file is @generated
import typing as t

from ..serialization import StrEnum


class FieldErrorCode(StrEnum):
    """Why a field is refused. New codes may be added without a new `Meteroid-Version`: a client
    reads one it does not know as `invalid`."""

    REQUIRED = "required"
    INVALID = "invalid"
    UNKNOWN = "unknown"
    NOT_FOUND = "not_found"
    ARCHIVED = "archived"
    AMBIGUOUS = "ambiguous"
    DUPLICATE = "duplicate"
    NOT_EXPRESSIBLE = "not_expressible"
    PRESET_CONFLICT = "preset_conflict"
    WHEN_REFUSED = "when_refused"
    NOT_REDEEMABLE = "not_redeemable"
    ALREADY_REDEEMED = "already_redeemed"
    ALREADY_APPLIED = "already_applied"
    NOT_ELIGIBLE = "not_eligible"
    NOT_APPLICABLE = "not_applicable"


FieldErrorCodeLiteral: t.TypeAlias = t.Literal[
    "required",
    "invalid",
    "unknown",
    "not_found",
    "archived",
    "ambiguous",
    "duplicate",
    "not_expressible",
    "preset_conflict",
    "when_refused",
    "not_redeemable",
    "already_redeemed",
    "already_applied",
    "not_eligible",
    "not_applicable",
]
"""The values of :class:`FieldErrorCode`, which arguments take as plain strings too."""
