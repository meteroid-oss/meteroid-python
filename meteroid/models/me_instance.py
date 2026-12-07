# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .edition import Edition
    from .me_license import MeLicense


@dataclasses.dataclass(kw_only=True)
class MeInstance(BaseModel):
    """The instance serving the API."""

    edition: Edition

    license: MeLicense | None = None
    """A self-hosted Enterprise instance's license; absent in the other editions."""
