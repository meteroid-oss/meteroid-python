# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .charge_price import ChargePrice, ChargePriceParam
    from .entitlement_input import EntitlementInput, EntitlementInputParam


@dataclasses.dataclass(kw_only=True)
class UpdateAddOn(BaseModel):
    """A merge patch. `prices` replaces every price of the charge; how it bills never changes."""

    description: str | None | Unset = UNSET
    """4,096 characters at most; `null` clears it."""

    entitlements: (
        t.Sequence[EntitlementInput | EntitlementInputParam] | None | Unset
    ) = UNSET
    """Replaces its rows: one sent the same keeps its id and history, one changed is succeeded,
    one left out is revoked; `[]` revokes them all."""

    max_instances: int | None | Unset = UNSET
    """How many a subscription may hold, 1 or more; `null`: no limit."""

    name: str | None | Unset = UNSET
    """1 to 255 characters; it cannot be cleared."""

    prices: t.Sequence[ChargePrice | ChargePriceParam] | None | Unset = UNSET
    """Replaces every price of the charge: one per currency and cadence, each `*`. Prices
    billing the add-on another way than it bills are refused (`not_expressible`)."""

    self_serviceable: bool | None | Unset = UNSET
    """Customers may add it themselves (portal, checkout)."""


class UpdateAddOnParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateAddOn` as a dict, keyed by its JSON names: methods take either."""

    description: str | None
    """4,096 characters at most; `null` clears it."""

    entitlements: t.Sequence[EntitlementInput | EntitlementInputParam] | None
    """Replaces its rows: one sent the same keeps its id and history, one changed is succeeded,
    one left out is revoked; `[]` revokes them all."""

    max_instances: int | None
    """How many a subscription may hold, 1 or more; `null`: no limit."""

    name: str | None
    """1 to 255 characters; it cannot be cleared."""

    prices: t.Sequence[ChargePrice | ChargePriceParam] | None
    """Replaces every price of the charge: one per currency and cadence, each `*`. Prices
    billing the add-on another way than it bills are refused (`not_expressible`)."""

    self_serviceable: bool | None
    """Customers may add it themselves (portal, checkout)."""
