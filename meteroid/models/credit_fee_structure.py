# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CreditFeeStructure(BaseModel):
    """The `CreditFeeStructure` object."""

    type: t.Literal["CREDIT"] = "CREDIT"


class CreditFeeStructureParam(t.TypedDict):
    """The JSON of :class:`CreditFeeStructure` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["CREDIT"]
