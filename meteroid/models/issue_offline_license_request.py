# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class IssueOfflineLicenseRequest(BaseModel):
    """The `IssueOfflineLicenseRequest` object."""

    valid_days: int
    """Lifetime of the offline license, 1 to 400 days."""

    instance_id: str | None | Unset = UNSET
    """The installation's id as it reports it, up to 255 characters without spaces: the license
    names it (`aud`) and stays bound to it. Without one, the license is not tied to one."""


class _IssueOfflineLicenseRequestParamRequired(t.TypedDict):
    valid_days: int
    """Lifetime of the offline license, 1 to 400 days."""


class IssueOfflineLicenseRequestParam(
    _IssueOfflineLicenseRequestParamRequired, total=False
):
    """The JSON of :class:`IssueOfflineLicenseRequest` as a dict, keyed by its JSON names: methods take either."""

    instance_id: str | None
    """The installation's id as it reports it, up to 255 characters without spaces: the license
    names it (`aud`) and stays bound to it. Without one, the license is not tied to one."""
