# this file is @generated
import typing as t

from ..serialization import StrEnum


class TrialPaymentMethod(StrEnum):
    """Whether sign-up, checkout and the pricing page ask for a payment method to start the trial:
    `required` or `optional`. A subscription's activation decides for itself."""

    REQUIRED = "required"
    OPTIONAL = "optional"


TrialPaymentMethodLiteral: t.TypeAlias = t.Literal["required", "optional"]
"""The values of :class:`TrialPaymentMethod`, which arguments take as plain strings too."""
