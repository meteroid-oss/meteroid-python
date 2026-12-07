# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class CreateOAuthApp(BaseModel):
    """An OAuth app to create."""

    name: str | None | Unset = UNSET
    """Shown on the consent screen; required, not blank."""

    redirect_uris: list[str] | None = None
    """Where the authorization endpoint may send the code back, matched exactly; one at least."""

    scopes: list[str] | None | Unset = UNSET
    """The scopes the app may be granted; `connect:full` when left out."""


class CreateOAuthAppParam(t.TypedDict, total=False):
    """The JSON of :class:`CreateOAuthApp` as a dict, keyed by its JSON names: methods take either."""

    name: str | None
    """Shown on the consent screen; required, not blank."""

    redirect_uris: list[str]
    """Where the authorization endpoint may send the code back, matched exactly; one at least."""

    scopes: list[str] | None
    """The scopes the app may be granted; `connect:full` when left out."""
