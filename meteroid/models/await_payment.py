# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class AwaitPayment(BaseModel):
    """Its opening invoice is issued and it turns active once paid."""

    type: t.Literal["await_payment"] = "await_payment"
    """`await_payment`: names this variant of `TrialMissingPaymentMethod`."""


class AwaitPaymentParam(t.TypedDict):
    """The JSON of :class:`AwaitPayment` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["await_payment"]
    """`await_payment`: names this variant of `TrialMissingPaymentMethod`."""
