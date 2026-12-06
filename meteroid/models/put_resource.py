# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class PutResource(BaseModel):
    """The resource's name and attributes, replaced whole; its archive is unchanged."""

    attributes: dict[str, str] | None = None
    """From the type's closed lists, without the type's code."""

    name: str | None | Unset = UNSET


class PutResourceParam(t.TypedDict, total=False):
    """The JSON of :class:`PutResource` as a dict, keyed by its JSON names: methods take either."""

    attributes: dict[str, str]
    """From the type's closed lists, without the type's code."""

    name: str | None
