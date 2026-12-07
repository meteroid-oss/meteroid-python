# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .add_on_ref import AddOnRef


@dataclasses.dataclass(kw_only=True)
class RequestedAddOn(BaseModel):
    """An add-on asked for, or a trial of it."""

    add_on: AddOnRef

    id: str

    type: t.Literal["add_on"] = "add_on"
    """`add_on`: names this variant of `FeatureRequestItem`."""

    trial_days: int | None = None
