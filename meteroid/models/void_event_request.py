# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class VoidEventRequest(BaseModel):
    """The `VoidEventRequest` object."""

    customer_alias: str | None | Unset = UNSET
    """External customer alias of the event. Set this or `customer_id`."""

    customer_id: str | None | Unset = UNSET
    """Meteroid customer ID of the event. Set this or `customer_alias`."""


class VoidEventRequestParam(t.TypedDict, total=False):
    """The JSON of :class:`VoidEventRequest` as a dict, keyed by its JSON names: methods take either."""

    customer_alias: str | None
    """External customer alias of the event. Set this or `customer_id`."""

    customer_id: str | None
    """Meteroid customer ID of the event. Set this or `customer_alias`."""
