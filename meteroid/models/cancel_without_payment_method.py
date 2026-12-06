# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CancelWithoutPaymentMethod(BaseModel):
    """It ends with the trial, nothing invoiced."""

    type: t.Literal["cancel"] = "cancel"
    """`cancel`: names this variant of `TrialMissingPaymentMethod`."""


class CancelWithoutPaymentMethodParam(t.TypedDict):
    """The JSON of :class:`CancelWithoutPaymentMethod` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["cancel"]
    """`cancel`: names this variant of `TrialMissingPaymentMethod`."""
