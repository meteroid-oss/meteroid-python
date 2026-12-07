# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .custom_property_option import CustomPropertyOption, CustomPropertyOptionParam


@dataclasses.dataclass(kw_only=True)
class CustomPropertyConfig(BaseModel):
    """What a value is checked against; only the fields of the property's type are read."""

    max: float | None = None
    """The upper bound of a `number`, inclusive."""

    max_length: int | None = None
    """The longest a `text` may be."""

    min: float | None = None
    """The bounds of a `number`, inclusive."""

    options: list[CustomPropertyOption] | None = None
    """The choices of a `single_select` or `multi_select`."""


class CustomPropertyConfigParam(t.TypedDict, total=False):
    """The JSON of :class:`CustomPropertyConfig` as a dict, keyed by its JSON names: methods take either."""

    max: float | None
    """The upper bound of a `number`, inclusive."""

    max_length: int | None
    """The longest a `text` may be."""

    min: float | None
    """The bounds of a `number`, inclusive."""

    options: t.Sequence[CustomPropertyOption | CustomPropertyOptionParam] | None
    """The choices of a `single_select` or `multi_select`."""
