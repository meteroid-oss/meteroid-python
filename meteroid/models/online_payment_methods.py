# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class OnlinePaymentMethods(BaseModel):
    """Card and direct debit through the invoicing entity's providers."""

    type: t.Literal["online"] = "online"
    """`online`: names this variant of `PaymentMethods`."""

    card: bool | None = None
    """Whether a card pays; as the invoicing entity offers when left out."""

    direct_debit: bool | None = None
    """Whether a direct debit pays; as the invoicing entity offers when left out."""


class _OnlinePaymentMethodsParamRequired(t.TypedDict):
    type: t.Literal["online"]
    """`online`: names this variant of `PaymentMethods`."""


class OnlinePaymentMethodsParam(_OnlinePaymentMethodsParamRequired, total=False):
    """The JSON of :class:`OnlinePaymentMethods` as a dict, keyed by its JSON names: methods take either."""

    card: bool | None
    """Whether a card pays; as the invoicing entity offers when left out."""

    direct_debit: bool | None
    """Whether a direct debit pays; as the invoicing entity offers when left out."""
