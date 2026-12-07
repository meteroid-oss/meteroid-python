# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .actor_kind import ActorKind, ActorKindLiteral


@dataclasses.dataclass(kw_only=True)
class ChangeActor(BaseModel):
    """Who made a change."""

    type: ActorKind
    """What made the change."""

    id: str | None = None
    """The user's, API key's or customer's id."""


class _ChangeActorParamRequired(t.TypedDict):
    type: ActorKind | ActorKindLiteral | str
    """What made the change."""


class ChangeActorParam(_ChangeActorParamRequired, total=False):
    """The JSON of :class:`ChangeActor` as a dict, keyed by its JSON names: methods take either."""

    id: str | None
    """The user's, API key's or customer's id."""
