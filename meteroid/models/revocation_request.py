# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class RevocationRequest(BaseModel):
    """Token revocation request"""

    token: str
    """The token to revoke"""

    token_type_hint: str | None | Unset = UNSET
    """Optional hint about the token type (access_token or refresh_token)"""


class _RevocationRequestParamRequired(t.TypedDict):
    token: str
    """The token to revoke"""


class RevocationRequestParam(_RevocationRequestParamRequired, total=False):
    """The JSON of :class:`RevocationRequest` as a dict, keyed by its JSON names: methods take either."""

    token_type_hint: str | None
    """Optional hint about the token type (access_token or refresh_token)"""
