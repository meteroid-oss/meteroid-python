# this file is @generated
import typing as t

from ..serialization import StrEnum


class UsageAtZero(StrEnum):
    """What a customer's usage does once the credit it can use runs out, in the words of a feature's
    `at_limit`: what each subscription's plan says, or for this customer always refused at zero or
    always invoiced past it."""

    FOLLOW_PLAN = "follow_plan"
    DENY_NEW = "deny_new"
    ALLOW_AND_BILL = "allow_and_bill"


UsageAtZeroLiteral: t.TypeAlias = t.Literal["follow_plan", "deny_new", "allow_and_bill"]
"""The values of :class:`UsageAtZero`, which arguments take as plain strings too."""
