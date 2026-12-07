# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class RolloutCustomersInput(BaseModel):
    """The customers kept or set apart, each by id, external id or billing email."""

    exclude: list[str] | None = None

    include: list[str] | None = None
    """Only these customers; none: every customer."""


class RolloutCustomersInputParam(t.TypedDict, total=False):
    """The JSON of :class:`RolloutCustomersInput` as a dict, keyed by its JSON names: methods take either."""

    exclude: list[str]

    include: list[str]
    """Only these customers; none: every customer."""
