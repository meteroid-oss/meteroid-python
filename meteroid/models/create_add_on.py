# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .charge import Charge, ChargeParam
    from .entitlement_input import EntitlementInput, EntitlementInputParam


@dataclasses.dataclass(kw_only=True)
class CreateAddOn(BaseModel):
    """An add-on to create: a priced charge, with what it grants."""

    charge: Charge | ChargeParam
    """A priced charge (a quantity or a preset, and a price at least): one price per currency
    and cadence, each `*`. How it bills never changes once created."""

    name: str
    """1 to 255 characters."""

    code: str | None | Unset = UNSET
    """Unique per tenant, immutable; the name's slug when left out."""

    description: str | None | Unset = UNSET
    """4,096 characters at most."""

    entitlements: t.Sequence[EntitlementInput | EntitlementInputParam] | None = None
    """Its rows; `add` by default when it is bought several times or per seat, else `raise_to`."""

    max_instances: int | None | Unset = UNSET
    """How many a subscription may hold, 1 or more; none: no limit. One charging per seat is
    held once."""

    self_serviceable: bool | None = None
    """Customers may add it themselves (portal, checkout); `false` when left out."""


class _CreateAddOnParamRequired(t.TypedDict):
    charge: Charge | ChargeParam
    """A priced charge (a quantity or a preset, and a price at least): one price per currency
    and cadence, each `*`. How it bills never changes once created."""

    name: str
    """1 to 255 characters."""


class CreateAddOnParam(_CreateAddOnParamRequired, total=False):
    """The JSON of :class:`CreateAddOn` as a dict, keyed by its JSON names: methods take either."""

    code: str | None
    """Unique per tenant, immutable; the name's slug when left out."""

    description: str | None
    """4,096 characters at most."""

    entitlements: t.Sequence[EntitlementInput | EntitlementInputParam]
    """Its rows; `add` by default when it is bought several times or per seat, else `raise_to`."""

    max_instances: int | None
    """How many a subscription may hold, 1 or more; none: no limit. One charging per seat is
    held once."""

    self_serviceable: bool
    """Customers may add it themselves (portal, checkout); `false` when left out."""
