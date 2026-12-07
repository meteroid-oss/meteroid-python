# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class CreateProduct(BaseModel):
    """A product to create; it grants nothing until its features are made (`POST /features`). It
    takes no `entitlements`: they name its features, so they are set once those exist, with
    `PATCH /products/{id_or_code}`."""

    name: str
    """1 to 255 characters."""

    code: str | None | Unset = UNSET
    """Unique per tenant, immutable; the name's slug when left out."""

    color: str | None | Unset = UNSET
    """A color token (`slate`, `blue`, `green`, `amber`, `red`, `violet`, `pink`, `teal`)."""

    description: str | None | Unset = UNSET
    """4,096 characters at most."""

    family: str | None | Unset = UNSET
    """The product family, by code or id, live; the default family when left out."""

    icon: str | None | Unset = UNSET
    """A lucide icon name the dashboard ships (`box`, `cpu`, `users`…)."""


class _CreateProductParamRequired(t.TypedDict):
    name: str
    """1 to 255 characters."""


class CreateProductParam(_CreateProductParamRequired, total=False):
    """The JSON of :class:`CreateProduct` as a dict, keyed by its JSON names: methods take either."""

    code: str | None
    """Unique per tenant, immutable; the name's slug when left out."""

    color: str | None
    """A color token (`slate`, `blue`, `green`, `amber`, `red`, `violet`, `pink`, `teal`)."""

    description: str | None
    """4,096 characters at most."""

    family: str | None
    """The product family, by code or id, live; the default family when left out."""

    icon: str | None
    """A lucide icon name the dashboard ships (`box`, `cpu`, `users`…)."""
