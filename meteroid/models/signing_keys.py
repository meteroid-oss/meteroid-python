# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .licensing_endpoints import LicensingEndpoints
    from .signing_key import SigningKey


@dataclasses.dataclass(kw_only=True)
class SigningKeys(BaseModel):
    """What an installation verifies licenses with and talks to. The keys are few (the active one,
    then those rotated out): a resource, not a paged list."""

    endpoints: LicensingEndpoints
    """The public endpoints installations talk to."""

    keys: list[SigningKey]
    """The active key first. The first key is created on first issue."""
