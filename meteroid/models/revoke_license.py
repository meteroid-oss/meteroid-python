# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class RevokeLicense(BaseModel):
    """How a license is revoked; the body may be left out."""

    immediately: bool | None = None
    """Stop at once: the installation drops its license on its next refresh. Otherwise it keeps
    working until it expires, and is not renewed. False by default."""


class RevokeLicenseParam(t.TypedDict, total=False):
    """The JSON of :class:`RevokeLicense` as a dict, keyed by its JSON names: methods take either."""

    immediately: bool
    """Stop at once: the installation drops its license on its next refresh. Otherwise it keeps
    working until it expires, and is not renewed. False by default."""
