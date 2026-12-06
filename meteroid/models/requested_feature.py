# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .feature_ref import FeatureRef


@dataclasses.dataclass(kw_only=True)
class RequestedFeature(BaseModel):
    """A feature asked for: access, a trial, or more of a limit."""

    feature: FeatureRef

    id: str

    type: t.Literal["feature"] = "feature"
    """`feature`: names this variant of `FeatureRequestItem`."""

    entitlement_id: str | None = None
    """The customer override accepting the request granted for this feature."""

    trial_days: int | None = None
    """A trial: the override granted ends after so many days."""

    value: str | None = None
    """A limit (a decimal or `unlimited`) or a value; none asks for access."""
