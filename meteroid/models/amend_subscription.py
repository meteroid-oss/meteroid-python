# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .add_on_changes import AddOnChanges, AddOnChangesParam
    from .charge_changes import ChargeChanges, ChargeChangesParam
    from .when import When, WhenParam


@dataclasses.dataclass(kw_only=True)
class AmendSubscription(BaseModel):
    """Changes to a subscription's charges and add-ons, its plan kept."""

    add_ons: AddOnChanges | AddOnChangesParam | None = None
    """Add-ons added, held at another quantity or removed."""

    charges: ChargeChanges | ChargeChangesParam | None = None
    """Charges added, repriced or removed."""

    when: When | WhenParam | None | Unset = UNSET
    """Required: `immediate` or `period_end`."""


class AmendSubscriptionParam(t.TypedDict, total=False):
    """The JSON of :class:`AmendSubscription` as a dict, keyed by its JSON names: methods take either."""

    add_ons: AddOnChanges | AddOnChangesParam
    """Add-ons added, held at another quantity or removed."""

    charges: ChargeChanges | ChargeChangesParam
    """Charges added, repriced or removed."""

    when: When | WhenParam | None
    """Required: `immediate` or `period_end`."""
