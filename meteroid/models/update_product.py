# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .entitlement_input import EntitlementInput, EntitlementInputParam


@dataclasses.dataclass(kw_only=True)
class UpdateProduct(BaseModel):
    """A merge patch: a field left out is unchanged, `null` clears it."""

    color: str | None | Unset = UNSET
    """A color token (`slate`, `blue`, `green`, `amber`, `red`, `violet`, `pink`, `teal`)."""

    description: str | None | Unset = UNSET
    """4,096 characters at most."""

    entitlements: (
        t.Sequence[EntitlementInput | EntitlementInputParam] | None | Unset
    ) = UNSET
    """The default rows of its features, replaced together: each names one of its features, and
    one of its features left out loses its defaults. Features are made with their product
    (`POST /features`)."""

    icon: str | None | Unset = UNSET
    """A lucide icon name the dashboard ships (`box`, `cpu`, `users`…)."""

    name: str | None | Unset = UNSET
    """1 to 255 characters; it cannot be cleared."""


class UpdateProductParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateProduct` as a dict, keyed by its JSON names: methods take either."""

    color: str | None
    """A color token (`slate`, `blue`, `green`, `amber`, `red`, `violet`, `pink`, `teal`)."""

    description: str | None
    """4,096 characters at most."""

    entitlements: t.Sequence[EntitlementInput | EntitlementInputParam] | None
    """The default rows of its features, replaced together: each names one of its features, and
    one of its features left out loses its defaults. Features are made with their product
    (`POST /features`)."""

    icon: str | None
    """A lucide icon name the dashboard ships (`box`, `cpu`, `users`…)."""

    name: str | None
    """1 to 255 characters; it cannot be cleared."""
