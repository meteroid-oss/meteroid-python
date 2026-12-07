# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class BankTransferPayment(BaseModel):
    """Paid by bank transfer."""

    type: t.Literal["bank_transfer"] = "bank_transfer"
    """`bank_transfer`: names this variant of `PaymentMethods`."""

    bank_account: str | None = None
    """The bank account printed on its invoices; the invoicing entity's when left out."""


class _BankTransferPaymentParamRequired(t.TypedDict):
    type: t.Literal["bank_transfer"]
    """`bank_transfer`: names this variant of `PaymentMethods`."""


class BankTransferPaymentParam(_BankTransferPaymentParamRequired, total=False):
    """The JSON of :class:`BankTransferPayment` as a dict, keyed by its JSON names: methods take either."""

    bank_account: str | None
    """The bank account printed on its invoices; the invoicing entity's when left out."""
