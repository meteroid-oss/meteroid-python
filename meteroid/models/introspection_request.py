# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class IntrospectionRequest(BaseModel):
    """Token introspection request"""

    token: str
    """The token to introspect"""


class IntrospectionRequestParam(t.TypedDict):
    """The JSON of :class:`IntrospectionRequest` as a dict, keyed by its JSON names: methods take either."""

    token: str
    """The token to introspect"""
