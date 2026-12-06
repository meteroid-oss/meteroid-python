# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class OptionInput(BaseModel):
    """An option of a draft: one way of buying the version ("Monthly", "Annual"), its prices named
    by its `alias`. 20 a version at most."""

    name: str
    """What a buyer reads, 1 to 255 characters."""

    alias: str | None | Unset = UNSET
    """Lowercase letters, digits, `-` and `_`; the name's slug when left out. Keep an option's
    alias from one version to the next: subscriptions name their option by it."""

    default: bool | None = None
    """One option at most; the first is the default when none says so."""

    hidden: bool | None = None
    """Sold when named, never advertised (off the pricing page and the portal); the default
    option is never hidden."""


class _OptionInputParamRequired(t.TypedDict):
    name: str
    """What a buyer reads, 1 to 255 characters."""


class OptionInputParam(_OptionInputParamRequired, total=False):
    """The JSON of :class:`OptionInput` as a dict, keyed by its JSON names: methods take either."""

    alias: str | None
    """Lowercase letters, digits, `-` and `_`; the name's slug when left out. Keep an option's
    alias from one version to the next: subscriptions name their option by it."""

    default: bool
    """One option at most; the first is the default when none says so."""

    hidden: bool
    """Sold when named, never advertised (off the pricing page and the portal); the default
    option is never hidden."""
