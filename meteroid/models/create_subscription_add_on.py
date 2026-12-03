# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .add_on_id import AddOnId
    from .subscription_add_on_customization import (
        SubscriptionAddOnCustomization,
        SubscriptionAddOnCustomizationParam,
    )


@dataclasses.dataclass(kw_only=True)
class CreateSubscriptionAddOn(BaseModel):
    """The `CreateSubscriptionAddOn` object."""

    add_on_id: AddOnId

    customization: (
        SubscriptionAddOnCustomization
        | SubscriptionAddOnCustomizationParam
        | None
        | Unset
    ) = UNSET

    quantity: int | None = None


class _CreateSubscriptionAddOnParamRequired(t.TypedDict):
    add_on_id: AddOnId


class CreateSubscriptionAddOnParam(_CreateSubscriptionAddOnParamRequired, total=False):
    """The JSON of :class:`CreateSubscriptionAddOn` as a dict, keyed by its JSON names: methods take either."""

    customization: (
        SubscriptionAddOnCustomization | SubscriptionAddOnCustomizationParam | None
    )

    quantity: int
