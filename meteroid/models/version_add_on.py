# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class VersionAddOn(BaseModel):
    """An add-on the version offers."""

    add_on: str
    """The add-on, by code (id or code on input)."""

    max_instances: int | None = None
    """How many of it a subscription may hold; overrides the add-on's own."""

    self_serviceable: bool | None = None
    """Customers may add it themselves (portal, checkout); overrides the add-on's own."""


class _VersionAddOnParamRequired(t.TypedDict):
    add_on: str
    """The add-on, by code (id or code on input)."""


class VersionAddOnParam(_VersionAddOnParamRequired, total=False):
    """The JSON of :class:`VersionAddOn` as a dict, keyed by its JSON names: methods take either."""

    max_instances: int
    """How many of it a subscription may hold; overrides the add-on's own."""

    self_serviceable: bool
    """Customers may add it themselves (portal, checkout); overrides the add-on's own."""
