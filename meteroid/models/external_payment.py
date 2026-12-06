# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class ExternalPayment(BaseModel):
    """Collected outside Meteroid: its invoices offer no way to pay."""

    type: t.Literal["external"] = "external"
    """`external`: names this variant of `PaymentMethods`."""


class ExternalPaymentParam(t.TypedDict):
    """The JSON of :class:`ExternalPayment` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["external"]
    """`external`: names this variant of `PaymentMethods`."""
