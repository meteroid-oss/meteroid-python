# this file is @generated
import typing as t

from ..serialization import StrEnum


class CouponRefusalReason(StrEnum):
    """What a `not_redeemable` or `not_applicable` refusal is about: `not_yet_valid`, `expired`,
    `archived` (the coupon or its offer), `disabled`, `limit_reached`; `plan`, `add_ons`,
    `currency` (credit in another), `no_amount_in` (a fixed amount missing in the currency),
    `trial` (an offer with a trial on a running subscription), `ends_before` (the subscription
    ends before its discounts would start)."""

    NOT_YET_VALID = "not_yet_valid"
    EXPIRED = "expired"
    ARCHIVED = "archived"
    DISABLED = "disabled"
    LIMIT_REACHED = "limit_reached"
    PLAN = "plan"
    ADD_ONS = "add_ons"
    CURRENCY = "currency"
    NO_AMOUNT_IN = "no_amount_in"
    TRIAL = "trial"
    ENDS_BEFORE = "ends_before"


CouponRefusalReasonLiteral: t.TypeAlias = t.Literal[
    "not_yet_valid",
    "expired",
    "archived",
    "disabled",
    "limit_reached",
    "plan",
    "add_ons",
    "currency",
    "no_amount_in",
    "trial",
    "ends_before",
]
"""The values of :class:`CouponRefusalReason`, which arguments take as plain strings too."""
