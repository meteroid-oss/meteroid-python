# this file is @generated
import typing as t

from ..serialization import StrEnum


class GrantKind(StrEnum):
    """The group a grant is shown in: `included` (credit a plan includes, renewed with it),
    `prepaid` (credit bought), `bonus` (credit given) or `account_balance` (the customer's money
    that pays any invoice: credit notes, returned invoices, the balance from before grants)."""

    INCLUDED = "included"
    PREPAID = "prepaid"
    BONUS = "bonus"
    ACCOUNT_BALANCE = "account_balance"


GrantKindLiteral: t.TypeAlias = t.Literal[
    "included", "prepaid", "bonus", "account_balance"
]
"""The values of :class:`GrantKind`, which arguments take as plain strings too."""
