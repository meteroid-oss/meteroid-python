# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .on_decrease import OnDecrease, OnDecreaseLiteral
    from .on_increase import OnIncrease, OnIncreaseLiteral


@dataclasses.dataclass(kw_only=True)
class UpdateManagedQuantity(BaseModel):
    """A merge patch; the code never changes."""

    name: str | None | Unset = UNSET
    """1 to 255 characters."""

    on_decrease: OnDecrease | OnDecreaseLiteral | str | None | Unset = UNSET
    """Applies to the changes made from then on."""

    on_increase: OnIncrease | OnIncreaseLiteral | str | None | Unset = UNSET
    """Applies to the changes made from then on."""


class UpdateManagedQuantityParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateManagedQuantity` as a dict, keyed by its JSON names: methods take either."""

    name: str | None
    """1 to 255 characters."""

    on_decrease: OnDecrease | OnDecreaseLiteral | str | None
    """Applies to the changes made from then on."""

    on_increase: OnIncrease | OnIncreaseLiteral | str | None
    """Applies to the changes made from then on."""
