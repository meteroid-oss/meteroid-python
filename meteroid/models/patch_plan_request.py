# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class PatchPlanRequest(BaseModel):
    """The `PatchPlanRequest` object."""

    description: str | None | Unset = UNSET

    name: str | None | Unset = UNSET

    self_service_rank: int | None | Unset = UNSET

    sold_for_resource_type_id: str | None | Unset = UNSET
    """"Sold for": the resource type its subscriptions are for, `null` for the customer."""


class PatchPlanRequestParam(t.TypedDict, total=False):
    """The JSON of :class:`PatchPlanRequest` as a dict, keyed by its JSON names: methods take either."""

    description: str | None

    name: str | None

    self_service_rank: int | None

    sold_for_resource_type_id: str | None
    """"Sold for": the resource type its subscriptions are for, `null` for the customer."""
