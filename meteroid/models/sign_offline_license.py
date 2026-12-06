# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class SignOfflineLicense(BaseModel):
    """An offline license to sign from an existing license."""

    instance_id: str | None | Unset = UNSET
    """The installation's id as it reports it: the license names it and stays bound to it. A
    license bound already is signed for its installation only."""

    validity_days: int | None | Unset = UNSET
    """The signed license's lifetime, 1 to 400 days."""


class SignOfflineLicenseParam(t.TypedDict, total=False):
    """The JSON of :class:`SignOfflineLicense` as a dict, keyed by its JSON names: methods take either."""

    instance_id: str | None
    """The installation's id as it reports it: the license names it and stays bound to it. A
    license bound already is signed for its installation only."""

    validity_days: int | None
    """The signed license's lifetime, 1 to 400 days."""
