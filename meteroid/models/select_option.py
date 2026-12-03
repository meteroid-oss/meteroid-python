# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class SelectOption(BaseModel):
    """The `SelectOption` object."""

    value: str

    label: str | None = None


class _SelectOptionParamRequired(t.TypedDict):
    value: str


class SelectOptionParam(_SelectOptionParamRequired, total=False):
    """The JSON of :class:`SelectOption` as a dict, keyed by its JSON names: methods take either."""

    label: str | None
