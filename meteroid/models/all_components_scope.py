# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class AllComponentsScope(BaseModel):
    """Every revenue line counts toward the floor."""

    type: t.Literal["all_components"] = "all_components"


class AllComponentsScopeParam(t.TypedDict):
    """The JSON of :class:`AllComponentsScope` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["all_components"]
