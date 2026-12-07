# this file is @generated
import typing as t

from ..serialization import StrEnum


class SeatActivation(StrEnum):
    """When the seats an increase adds are in force: `immediate` at once, their prorated invoice
    issued beside them as the subscription's invoicing says; `on_payment` once the invoice billing
    them is paid, the change `pending_payment` until then (an increase billing nothing applies at
    once)."""

    IMMEDIATE = "immediate"
    ON_PAYMENT = "on_payment"


SeatActivationLiteral: t.TypeAlias = t.Literal["immediate", "on_payment"]
"""The values of :class:`SeatActivation`, which arguments take as plain strings too."""
