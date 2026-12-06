# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CustomPropertyOption(BaseModel):
    """A choice of a `single_select` or `multi_select` property."""

    value: str
    """The value a resource holds when it is chosen."""

    label: str | None = None
    """Shown in place of the value."""


class _CustomPropertyOptionParamRequired(t.TypedDict):
    value: str
    """The value a resource holds when it is chosen."""


class CustomPropertyOptionParam(_CustomPropertyOptionParamRequired, total=False):
    """The JSON of :class:`CustomPropertyOption` as a dict, keyed by its JSON names: methods take either."""

    label: str | None
    """Shown in place of the value."""
