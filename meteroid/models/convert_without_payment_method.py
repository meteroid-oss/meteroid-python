# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class ConvertWithoutPaymentMethod(BaseModel):
    """It converts as with a payment method, active with its opening invoice unpaid, as trials did
    before `await_payment` existed: the trials running then and the plan trials moved to offers."""

    type: t.Literal["convert"] = "convert"
    """`convert`: names this variant of `TrialMissingPaymentMethod`."""


class ConvertWithoutPaymentMethodParam(t.TypedDict):
    """The JSON of :class:`ConvertWithoutPaymentMethod` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["convert"]
    """`convert`: names this variant of `TrialMissingPaymentMethod`."""
