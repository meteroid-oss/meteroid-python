# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class RequestFeature(BaseModel):
    """A feature: access with no `value`, or a limit (a decimal or `unlimited`) or a value."""

    feature: str
    """The feature, by code or id."""

    type: t.Literal["feature"] = "feature"
    """`feature`: names this variant of `CreateFeatureRequestItem`."""

    trial_days: int | None | Unset = UNSET
    """Asks for a trial of so many days (1 to 365)."""

    value: str | None | Unset = UNSET


class _RequestFeatureParamRequired(t.TypedDict):
    feature: str
    """The feature, by code or id."""

    type: t.Literal["feature"]
    """`feature`: names this variant of `CreateFeatureRequestItem`."""


class RequestFeatureParam(_RequestFeatureParamRequired, total=False):
    """The JSON of :class:`RequestFeature` as a dict, keyed by its JSON names: methods take either."""

    trial_days: int | None
    """Asks for a trial of so many days (1 to 365)."""

    value: str | None
