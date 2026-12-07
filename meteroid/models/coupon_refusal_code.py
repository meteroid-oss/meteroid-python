# this file is @generated
import typing as t

from ..serialization import StrEnum


class CouponRefusalCode(StrEnum):
    """Why a code is refused: `not_found` no live coupon has it; `ambiguous` several match it, none
    exactly; `not_redeemable` not now (see `reason`); `already_redeemed` the customer already
    redeemed it, or had its offer; `already_applied` its offer is already the subscription's;
    `not_eligible` the customer is outside its eligibility; `not_applicable` not for this
    purchase (see `reason`)."""

    NOT_FOUND = "not_found"
    AMBIGUOUS = "ambiguous"
    NOT_REDEEMABLE = "not_redeemable"
    ALREADY_REDEEMED = "already_redeemed"
    ALREADY_APPLIED = "already_applied"
    NOT_ELIGIBLE = "not_eligible"
    NOT_APPLICABLE = "not_applicable"


CouponRefusalCodeLiteral: t.TypeAlias = t.Literal[
    "not_found",
    "ambiguous",
    "not_redeemable",
    "already_redeemed",
    "already_applied",
    "not_eligible",
    "not_applicable",
]
"""The values of :class:`CouponRefusalCode`, which arguments take as plain strings too."""
