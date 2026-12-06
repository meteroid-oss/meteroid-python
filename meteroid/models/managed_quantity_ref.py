# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class ManagedQuantityRef(BaseModel):
    """A count each subscription holds and changes (seats), shared by the charges naming it."""

    quantity: str
    """The managed quantity, by code or id."""

    type: t.Literal["managed"] = "managed"
    """`managed`: names this variant of `Quantity`."""

    initial: int | None = None
    """Refused: a subscription sets its starting count."""

    max: int | None = None
    """The most units a subscription holds."""

    min: int | None = None
    """The fewest units a subscription holds."""


class _ManagedQuantityRefParamRequired(t.TypedDict):
    quantity: str
    """The managed quantity, by code or id."""

    type: t.Literal["managed"]
    """`managed`: names this variant of `Quantity`."""


class ManagedQuantityRefParam(_ManagedQuantityRefParamRequired, total=False):
    """The JSON of :class:`ManagedQuantityRef` as a dict, keyed by its JSON names: methods take either."""

    initial: int
    """Refused: a subscription sets its starting count."""

    max: int
    """The most units a subscription holds."""

    min: int
    """The fewest units a subscription holds."""
