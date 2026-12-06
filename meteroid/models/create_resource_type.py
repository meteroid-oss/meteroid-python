# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CreateResourceType(BaseModel):
    """A resource type to create."""

    code: str
    """Lowercase letters, digits and underscores (`site`); immutable."""

    keys: list[str]
    """At least one, the canonical first (`["site_id", "website_id"]`). A key another type holds
    is `409 code_taken` at `/keys`."""

    name: str
    """What one is called (`Site`), 1 to 255 characters."""

    plural_name: str
    """What several are called (`Sites`)."""

    attributes: dict[str, list[str]] | None = None
    """Each attribute with its closed list of values; none when left out."""


class _CreateResourceTypeParamRequired(t.TypedDict):
    code: str
    """Lowercase letters, digits and underscores (`site`); immutable."""

    keys: list[str]
    """At least one, the canonical first (`["site_id", "website_id"]`). A key another type holds
    is `409 code_taken` at `/keys`."""

    name: str
    """What one is called (`Site`), 1 to 255 characters."""

    plural_name: str
    """What several are called (`Sites`)."""


class CreateResourceTypeParam(_CreateResourceTypeParamRequired, total=False):
    """The JSON of :class:`CreateResourceType` as a dict, keyed by its JSON names: methods take either."""

    attributes: dict[str, list[str]]
    """Each attribute with its closed list of values; none when left out."""
