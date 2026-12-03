# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class RecordInvoicePaymentRequest(BaseModel):
    """The `RecordInvoicePaymentRequest` object."""

    amount: int
    """The positive amount received, in minor units of the invoice currency (e.g. cents)."""

    paid_at: datetime | None | Unset = UNSET
    """When the payment was received, at most a day ahead. Defaults to the current time."""

    reference: str | None | Unset = UNSET
    """Reference for the external payment, such as a bank transfer ID."""


class _RecordInvoicePaymentRequestParamRequired(t.TypedDict):
    amount: int
    """The positive amount received, in minor units of the invoice currency (e.g. cents)."""


class RecordInvoicePaymentRequestParam(
    _RecordInvoicePaymentRequestParamRequired, total=False
):
    """The JSON of :class:`RecordInvoicePaymentRequest` as a dict, keyed by its JSON names: methods take either."""

    paid_at: datetime | None
    """When the payment was received, at most a day ahead. Defaults to the current time."""

    reference: str | None
    """Reference for the external payment, such as a bank transfer ID."""
