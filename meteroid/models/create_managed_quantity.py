# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .on_decrease import OnDecrease, OnDecreaseLiteral
    from .on_increase import OnIncrease, OnIncreaseLiteral


@dataclasses.dataclass(kw_only=True)
class CreateManagedQuantity(BaseModel):
    """A managed quantity to create."""

    code: str
    """Lowercase letters, digits, `_` and `-`, 64 at most; unique per tenant, immutable."""

    name: str
    """1 to 255 characters."""

    on_decrease: OnDecrease | OnDecreaseLiteral | str | None = None
    """`at_period_end` when left out."""

    on_increase: OnIncrease | OnIncreaseLiteral | str | None = None
    """`immediately` when left out."""


class _CreateManagedQuantityParamRequired(t.TypedDict):
    code: str
    """Lowercase letters, digits, `_` and `-`, 64 at most; unique per tenant, immutable."""

    name: str
    """1 to 255 characters."""


class CreateManagedQuantityParam(_CreateManagedQuantityParamRequired, total=False):
    """The JSON of :class:`CreateManagedQuantity` as a dict, keyed by its JSON names: methods take either."""

    on_decrease: OnDecrease | OnDecreaseLiteral | str
    """`at_period_end` when left out."""

    on_increase: OnIncrease | OnIncreaseLiteral | str
    """`immediately` when left out."""
