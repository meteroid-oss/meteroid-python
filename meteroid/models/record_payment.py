# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class RecordPayment(BaseModel):
    """A payment received outside Meteroid (a bank transfer, a check)."""

    amount: int
    """In minor units of the invoice's currency, at most what is due."""

    paid_at: datetime | None | Unset = UNSET
    """When it was received, at most a day ahead; now when left out."""

    reference: str | None | Unset = UNSET
    """The transfer's reference."""


class _RecordPaymentParamRequired(t.TypedDict):
    amount: int
    """In minor units of the invoice's currency, at most what is due."""


class RecordPaymentParam(_RecordPaymentParamRequired, total=False):
    """The JSON of :class:`RecordPayment` as a dict, keyed by its JSON names: methods take either."""

    paid_at: datetime | None
    """When it was received, at most a day ahead; now when left out."""

    reference: str | None
    """The transfer's reference."""
