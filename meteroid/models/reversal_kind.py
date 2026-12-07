# this file is @generated
import typing as t

from ..serialization import StrEnum


class ReversalKind(StrEnum):
    """Why a payment was clawed back. `chargeback`, `debtor_recall` (a direct debit recalled) and
    `dispute` (lost) leave the invoice paid and mark the payment disputed; any other kind makes
    the amount due again."""

    REFUND = "refund"
    CHARGEBACK = "chargeback"
    DEBTOR_RECALL = "debtor_recall"
    INSUFFICIENT_FUNDS = "insufficient_funds"
    MANDATE_INVALID = "mandate_invalid"
    RETURNED = "returned"
    DISPUTE = "dispute"
    OTHER = "other"


ReversalKindLiteral: t.TypeAlias = t.Literal[
    "refund",
    "chargeback",
    "debtor_recall",
    "insufficient_funds",
    "mandate_invalid",
    "returned",
    "dispute",
    "other",
]
"""The values of :class:`ReversalKind`, which arguments take as plain strings too."""
