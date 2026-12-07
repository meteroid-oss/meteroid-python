# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class SignupInput(BaseModel):
    """The sign-up plan a new customer starts on, in its currency (else the plan's): the plan a
    product family's self-serve journey names, free or starting with a trial."""

    levels: dict[str, Decimal] | None = None
    """The level of each usage-levels charge of the sign-up plan, by product code, as the usage
    it includes: `{"api": "125000"}`. The lowest when left out."""

    product_family: str | None | Unset = UNSET
    """The product family, by id or code. Left out, the only family with a sign-up plan; refused
    when several have one, or none."""


class SignupInputParam(t.TypedDict, total=False):
    """The JSON of :class:`SignupInput` as a dict, keyed by its JSON names: methods take either."""

    levels: dict[str, Decimal]
    """The level of each usage-levels charge of the sign-up plan, by product code, as the usage
    it includes: `{"api": "125000"}`. The lowest when left out."""

    product_family: str | None
    """The product family, by id or code. Left out, the only family with a sign-up plan; refused
    when several have one, or none."""
