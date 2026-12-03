# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CustomTaxRate(BaseModel):
    """The `CustomTaxRate` object."""

    name: str

    rate: str
    """A decimal string; a JSON number is read too."""

    tax_code: str


class CustomTaxRateParam(t.TypedDict):
    """The JSON of :class:`CustomTaxRate` as a dict, keyed by its JSON names: methods take either."""

    name: str

    rate: str
    """A decimal string; a JSON number is read too."""

    tax_code: str
