# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class UpdateResourceType(BaseModel):
    """A merge patch: a field left out is unchanged; the lists replace. No field can be cleared."""

    attributes: dict[str, list[str]] | None | Unset = UNSET
    """Removing a value a resource or a row's condition uses is refused, the uses listed."""

    keys: list[str] | None | Unset = UNSET
    """The same clash check as on create; refused while a subscription for one of the type's
    resources prices a metric."""

    name: str | None | Unset = UNSET

    plural_name: str | None | Unset = UNSET


class UpdateResourceTypeParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateResourceType` as a dict, keyed by its JSON names: methods take either."""

    attributes: dict[str, list[str]] | None
    """Removing a value a resource or a row's condition uses is refused, the uses listed."""

    keys: list[str] | None
    """The same clash check as on create; refused while a subscription for one of the type's
    resources prices a metric."""

    name: str | None

    plural_name: str | None
