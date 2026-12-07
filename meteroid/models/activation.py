# this file is @generated
import typing as t

from ..serialization import StrEnum


class Activation(StrEnum):
    """What starts the subscription: `on_start` its start date; `on_checkout` the customer's
    checkout; `manual` an operator, from the dashboard or `POST /subscriptions/{id}/activate`."""

    ON_START = "on_start"
    ON_CHECKOUT = "on_checkout"
    MANUAL = "manual"


ActivationLiteral: t.TypeAlias = t.Literal["on_start", "on_checkout", "manual"]
"""The values of :class:`Activation`, which arguments take as plain strings too."""
