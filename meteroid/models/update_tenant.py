# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class UpdateTenant(BaseModel):
    """A JSON merge patch of the tenant."""

    available_currencies: list[str] | None | Unset = UNSET
    """Replaced whole (ISO 4217, at least one). A currency removed is refused to new customers,
    plans and invoices; what is already in it keeps it."""


class UpdateTenantParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateTenant` as a dict, keyed by its JSON names: methods take either."""

    available_currencies: list[str] | None
    """Replaced whole (ISO 4217, at least one). A currency removed is refused to new customers,
    plans and invoices; what is already in it keeps it."""
