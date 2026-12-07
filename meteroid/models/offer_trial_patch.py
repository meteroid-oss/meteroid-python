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
class OfferTrialPatch(BaseModel):
    """A merge patch of an offer's trial: a field left out is unchanged, `null` clears
    `entitlements_from`. `days` is required to give a trial to an offer without one."""

    at_end: TrialAtEndInput | TrialAtEndInputParam | None | Unset = UNSET

    days: int | None | Unset = UNSET

    entitlements_from: str | None | Unset = UNSET

    missing_payment_method: (
        TrialMissingPaymentMethodInput
        | TrialMissingPaymentMethodInputParam
        | None
        | Unset
    ) = UNSET

    payment_method: (
        TrialPaymentMethod | TrialPaymentMethodLiteral | str | None | Unset
    ) = UNSET


class OfferTrialPatchParam(t.TypedDict, total=False):
    """The JSON of :class:`OfferTrialPatch` as a dict, keyed by its JSON names: methods take either."""

    at_end: TrialAtEndInput | TrialAtEndInputParam | None

    days: int | None

    entitlements_from: str | None

    missing_payment_method: (
        TrialMissingPaymentMethodInput | TrialMissingPaymentMethodInputParam | None
    )

    payment_method: TrialPaymentMethod | TrialPaymentMethodLiteral | str | None
