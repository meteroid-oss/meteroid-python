# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .license import License


@dataclasses.dataclass(kw_only=True)
class OfflineLicense(BaseModel):
    """A signed license for an air-gapped installation, and the license it was signed from."""

    license: License
    """The license it was signed from."""

    offline_license: str
    """The signed license (a JWT) to install."""
