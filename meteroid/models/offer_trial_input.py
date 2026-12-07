# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .trial_at_end_input import TrialAtEndInput, TrialAtEndInputParam
    from .trial_missing_payment_method_input import (
        TrialMissingPaymentMethodInput,
        TrialMissingPaymentMethodInputParam,
    )
    from .trial_payment_method import TrialPaymentMethod, TrialPaymentMethodLiteral


@dataclasses.dataclass(kw_only=True)
class OfferTrialInput(BaseModel):
    """An offer's trial as written."""

    days: int

    at_end: TrialAtEndInput | TrialAtEndInputParam | None | Unset = UNSET
    """`convert` when left out."""

    entitlements_from: str | None | Unset = UNSET
    """The plan whose entitlements it gives, by code or id; the subscription's plan's when left
    out."""

    missing_payment_method: (
        TrialMissingPaymentMethodInput
        | TrialMissingPaymentMethodInputParam
        | None
        | Unset
    ) = UNSET
    """`await_payment` when left out."""

    payment_method: (
        TrialPaymentMethod | TrialPaymentMethodLiteral | str | None | Unset
    ) = UNSET
    """`required` when left out."""


class _OfferTrialInputParamRequired(t.TypedDict):
    days: int


class OfferTrialInputParam(_OfferTrialInputParamRequired, total=False):
    """The JSON of :class:`OfferTrialInput` as a dict, keyed by its JSON names: methods take either."""

    at_end: TrialAtEndInput | TrialAtEndInputParam | None
    """`convert` when left out."""

    entitlements_from: str | None
    """The plan whose entitlements it gives, by code or id; the subscription's plan's when left
    out."""

    missing_payment_method: (
        TrialMissingPaymentMethodInput | TrialMissingPaymentMethodInputParam | None
    )
    """`await_payment` when left out."""

    payment_method: TrialPaymentMethod | TrialPaymentMethodLiteral | str | None
    """`required` when left out."""
