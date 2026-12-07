# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .resource_name import ResourceName, ResourceNameParam


@dataclasses.dataclass(kw_only=True)
class ReportUsage(BaseModel):
    """A count your app reports for a limit it counts: `set` the count, or `add` to it (negative to
    remove), for the customer or for one resource."""

    add: Decimal | None | Unset = UNSET
    """A change of the count."""

    at: datetime | None | Unset = UNSET
    """When the count was true; the time received by default."""

    resource: ResourceName | ResourceNameParam | None | Unset = UNSET
    """The resource counted, stored or not: `{"id": …}`, or `{"type": …, "key": …}`. Left out:
    the customer as a whole."""

    set: Decimal | None | Unset = UNSET
    """The count now, not negative."""


class _ReportUsageParamRequired(t.TypedDict):
    pass


class _ReportUsageParamOptional(t.TypedDict, total=False):
    add: Decimal | None
    at: datetime | None
    resource: ResourceName | ResourceNameParam | None
    set: Decimal | None


class ReportUsageParam(_ReportUsageParamRequired, _ReportUsageParamOptional):
    """The JSON of :class:`ReportUsage` as a dict, keyed by its JSON names: methods take either."""
