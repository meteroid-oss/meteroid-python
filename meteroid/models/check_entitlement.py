# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .resource_name import ResourceName, ResourceNameParam


@dataclasses.dataclass(kw_only=True)
class CheckEntitlement(BaseModel):
    """What a check asks. `explain` and `current_count` take a secret key."""

    feature: str
    """The feature, by code or id."""

    attributes: dict[str, str] | None = None
    """Attributes of the resource, `{"site.environment": "staging"}`, for rows with a
    `condition`; a stored resource's own values win."""

    current_count: Decimal | None | Unset = UNSET
    """A limit counted by your app: the count to check, instead of the last one reported."""

    explain: bool | None = None
    """Adds how each level's value was made (`explain` on each level)."""

    requested: Decimal | None | Unset = UNSET
    """The units about to be used; 1 by default. `0` asks whether the customer is still within
    the limit: refused once usage is already past a limit that refuses, as a credit balance
    below 0 is."""

    resource: ResourceName | ResourceNameParam | None | Unset = UNSET
    """The resource the use is for, stored or not: `{"id": "res_…"}`, or
    `{"type": "site", "key": "s1"}`. Left out: the customer as a whole."""


class _CheckEntitlementParamRequired(t.TypedDict):
    feature: str
    """The feature, by code or id."""


class CheckEntitlementParam(_CheckEntitlementParamRequired, total=False):
    """The JSON of :class:`CheckEntitlement` as a dict, keyed by its JSON names: methods take either."""

    attributes: dict[str, str]
    """Attributes of the resource, `{"site.environment": "staging"}`, for rows with a
    `condition`; a stored resource's own values win."""

    current_count: Decimal | None
    """A limit counted by your app: the count to check, instead of the last one reported."""

    explain: bool
    """Adds how each level's value was made (`explain` on each level)."""

    requested: Decimal | None
    """The units about to be used; 1 by default. `0` asks whether the customer is still within
    the limit: refused once usage is already past a limit that refuses, as a credit balance
    below 0 is."""

    resource: ResourceName | ResourceNameParam | None
    """The resource the use is for, stored or not: `{"id": "res_…"}`, or
    `{"type": "site", "key": "s1"}`. Left out: the customer as a whole."""
