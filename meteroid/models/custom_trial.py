# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .trial_at_end_input import TrialAtEndInput, TrialAtEndInputParam
    from .trial_missing_payment_method_input import (
        TrialMissingPaymentMethodInput,
        TrialMissingPaymentMethodInputParam,
    )


@dataclasses.dataclass(kw_only=True)
class CustomTrial(BaseModel):
    """A trial of its own terms: `days` or an `end_date` (exclusive), one of them. It bills nothing;
    what it does at its end and without a payment method is the chosen offer's unless given."""

    type: t.Literal["custom"] = "custom"
    """`custom`: names this variant of `SubscriptionTrialInput`."""

    at_end: TrialAtEndInput | None = None
    """What its end does; the chosen offer's trial's when left out, else `convert`."""

    days: int | None = None
    """1 to 3,650."""

    end_date: date | None = None
    """After the billing start, 3,650 days at most."""

    entitlements_from: str | None = None
    """The plan whose entitlements it gives, by code or id; the chosen offer's trial's when left
    out."""

    missing_payment_method: TrialMissingPaymentMethodInput | None = None
    """What a converting end does without a payment method; the chosen offer's trial's when left
    out, else `await_payment`."""


class _CustomTrialParamRequired(t.TypedDict):
    type: t.Literal["custom"]
    """`custom`: names this variant of `SubscriptionTrialInput`."""


class CustomTrialParam(_CustomTrialParamRequired, total=False):
    """The JSON of :class:`CustomTrial` as a dict, keyed by its JSON names: methods take either."""

    at_end: TrialAtEndInput | TrialAtEndInputParam
    """What its end does; the chosen offer's trial's when left out, else `convert`."""

    days: int
    """1 to 3,650."""

    end_date: date
    """After the billing start, 3,650 days at most."""

    entitlements_from: str
    """The plan whose entitlements it gives, by code or id; the chosen offer's trial's when left
    out."""

    missing_payment_method: (
        TrialMissingPaymentMethodInput | TrialMissingPaymentMethodInputParam
    )
    """What a converting end does without a payment method; the chosen offer's trial's when left
    out, else `await_payment`."""
