# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PlanCatalogOffer(BaseModel):
    """A catalog offer as the plan's start offer, edited in the catalog."""

    offer: str
    """The catalog offer, by code or id."""

    type: t.Literal["catalog"] = "catalog"
    """`catalog`: names this variant of `PlanOfferInput`."""


class PlanCatalogOfferParam(t.TypedDict):
    """The JSON of :class:`PlanCatalogOffer` as a dict, keyed by its JSON names: methods take either."""

    offer: str
    """The catalog offer, by code or id."""

    type: t.Literal["catalog"]
    """`catalog`: names this variant of `PlanOfferInput`."""
