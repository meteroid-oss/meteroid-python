# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .feature_policy import FeaturePolicy, FeaturePolicyParam


@dataclasses.dataclass(kw_only=True)
class UpdateFeatureRequest(BaseModel):
    """Partial update. Code, kind and product are immutable."""

    description: str | None | Unset = UNSET
    """Omit to leave unchanged; send `null` to clear."""

    higher_is_better: bool | None | Unset = UNSET
    """Numbers only."""

    level: str | None | Unset = UNSET
    """Moves the rows on the feature's level with it. `null`: the customer."""

    name: str | None | Unset = UNSET

    policy: FeaturePolicy | FeaturePolicyParam | None | Unset = UNSET

    select_options: list[str] | None | Unset = UNSET
    """Selects only. An option a row still uses can't be removed."""

    select_ordered: bool | None | Unset = UNSET

    unit: str | None | Unset = UNSET


class UpdateFeatureRequestParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateFeatureRequest` as a dict, keyed by its JSON names: methods take either."""

    description: str | None
    """Omit to leave unchanged; send `null` to clear."""

    higher_is_better: bool | None
    """Numbers only."""

    level: str | None
    """Moves the rows on the feature's level with it. `null`: the customer."""

    name: str | None

    policy: FeaturePolicy | FeaturePolicyParam | None

    select_options: list[str] | None
    """Selects only. An option a row still uses can't be removed."""

    select_ordered: bool | None

    unit: str | None
