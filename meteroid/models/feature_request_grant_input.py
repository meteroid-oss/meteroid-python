# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class FeatureRequestGrantInput(BaseModel):
    """An override to grant for a requested feature."""

    feature: str
    """The requested feature, by code or id."""

    valid_until: datetime | None | Unset = UNSET
    """When the override ends: left out, after the trial asked for (else never); `null`, never."""

    value: str | None | Unset = UNSET
    """In place of the value asked for."""


class _FeatureRequestGrantInputParamRequired(t.TypedDict):
    feature: str
    """The requested feature, by code or id."""


class FeatureRequestGrantInputParam(
    _FeatureRequestGrantInputParamRequired, total=False
):
    """The JSON of :class:`FeatureRequestGrantInput` as a dict, keyed by its JSON names: methods take either."""

    valid_until: datetime | None
    """When the override ends: left out, after the trial asked for (else never); `null`, never."""

    value: str | None
    """In place of the value asked for."""
