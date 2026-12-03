# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class RevokeLicenseRequest(BaseModel):
    """The `RevokeLicenseRequest` object."""

    immediately: bool | None = None
    """Stop at once: the installation drops its license on its next refresh. Otherwise the
    license keeps working until it expires, and is not renewed."""


class RevokeLicenseRequestParam(t.TypedDict, total=False):
    """The JSON of :class:`RevokeLicenseRequest` as a dict, keyed by its JSON names: methods take either."""

    immediately: bool
    """Stop at once: the installation drops its license on its next refresh. Otherwise the
    license keeps working until it expires, and is not renewed."""
