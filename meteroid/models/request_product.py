# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class RequestProduct(BaseModel):
    """The `RequestProduct` object."""

    product: str
    """The product, by code or id."""

    type: t.Literal["product"] = "product"
    """`product`: names this variant of `CreateFeatureRequestItem`."""

    trial_days: int | None | Unset = UNSET
    """Asks for a trial of so many days (1 to 365)."""


class _RequestProductParamRequired(t.TypedDict):
    product: str
    """The product, by code or id."""

    type: t.Literal["product"]
    """`product`: names this variant of `CreateFeatureRequestItem`."""


class RequestProductParam(_RequestProductParamRequired, total=False):
    """The JSON of :class:`RequestProduct` as a dict, keyed by its JSON names: methods take either."""

    trial_days: int | None
    """Asks for a trial of so many days (1 to 365)."""
