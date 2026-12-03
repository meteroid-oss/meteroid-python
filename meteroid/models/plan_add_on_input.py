# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .add_on_id import AddOnId
    from .price_id import PriceId


@dataclasses.dataclass(kw_only=True)
class PlanAddOnInput(BaseModel):
    """The `PlanAddOnInput` object."""

    add_on_id: AddOnId

    max_instances: int | None | Unset = UNSET

    price_id: PriceId | None | Unset = UNSET

    self_serviceable: bool | None | Unset = UNSET


class _PlanAddOnInputParamRequired(t.TypedDict):
    add_on_id: AddOnId


class PlanAddOnInputParam(_PlanAddOnInputParamRequired, total=False):
    """The JSON of :class:`PlanAddOnInput` as a dict, keyed by its JSON names: methods take either."""

    max_instances: int | None

    price_id: PriceId | None

    self_serviceable: bool | None
