# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class CreateOAuthAppRequest(BaseModel):
    """The `CreateOAuthAppRequest` object."""

    name: str

    redirect_uris: list[str]

    scopes: list[str] | None | Unset = UNSET


class _CreateOAuthAppRequestParamRequired(t.TypedDict):
    name: str

    redirect_uris: list[str]


class CreateOAuthAppRequestParam(_CreateOAuthAppRequestParamRequired, total=False):
    """The JSON of :class:`CreateOAuthAppRequest` as a dict, keyed by its JSON names: methods take either."""

    scopes: list[str] | None
