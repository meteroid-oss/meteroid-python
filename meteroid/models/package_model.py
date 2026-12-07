# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PackageModel(BaseModel):
    """Units sold by packages, a started one billed whole."""

    package_price: Decimal
    """Per package, a decimal string in the currency's major unit."""

    package_size: int
    """Units a package holds, 1 or more."""

    type: t.Literal["package"] = "package"
    """`package`: names this variant of `PriceModel`."""


class PackageModelParam(t.TypedDict):
    """The JSON of :class:`PackageModel` as a dict, keyed by its JSON names: methods take either."""

    package_price: Decimal
    """Per package, a decimal string in the currency's major unit."""

    package_size: int
    """Units a package holds, 1 or more."""

    type: t.Literal["package"]
    """`package`: names this variant of `PriceModel`."""
