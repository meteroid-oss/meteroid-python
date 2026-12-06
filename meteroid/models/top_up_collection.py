# this file is @generated
import typing as t

from ..serialization import StrEnum


class TopUpCollection(StrEnum):
    """How a top-up is paid: `charge` a saved payment method now, or `send_invoice` and grant the
    credit once it is paid."""

    CHARGE = "charge"
    SEND_INVOICE = "send_invoice"


TopUpCollectionLiteral: t.TypeAlias = t.Literal["charge", "send_invoice"]
"""The values of :class:`TopUpCollection`, which arguments take as plain strings too."""
