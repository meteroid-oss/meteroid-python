# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .entitlement_input import EntitlementInput, EntitlementInputParam
    from .update_feature_type import UpdateFeatureType, UpdateFeatureTypeParam


@dataclasses.dataclass(kw_only=True)
class UpdateFeature(BaseModel):
    """A merge patch of the feature as written. The code never changes."""

    applies_per: str | None | Unset = UNSET
    """`null`: the customer. Refused while the feature has rows, or counts reported by your app."""

    custom_properties: dict[str, t.Any] | None | Unset = UNSET
    """Merged by key: `null` removes a property."""

    defaults: t.Sequence[EntitlementInput | EntitlementInputParam] | None | Unset = (
        UNSET
    )
    """Replaces the default rows; `[]` removes them."""

    description: str | None | Unset = UNSET

    group: str | None | Unset = UNSET
    """`null` removes it."""

    name: str | None | Unset = UNSET

    product: str | None | Unset = UNSET
    """`null`: every product's."""

    type: UpdateFeatureType | UpdateFeatureTypeParam | None | Unset = UNSET

    unit: str | None | Unset = UNSET


class UpdateFeatureParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateFeature` as a dict, keyed by its JSON names: methods take either."""

    applies_per: str | None
    """`null`: the customer. Refused while the feature has rows, or counts reported by your app."""

    custom_properties: dict[str, t.Any] | None
    """Merged by key: `null` removes a property."""

    defaults: t.Sequence[EntitlementInput | EntitlementInputParam] | None
    """Replaces the default rows; `[]` removes them."""

    description: str | None

    group: str | None
    """`null` removes it."""

    name: str | None

    product: str | None
    """`null`: every product's."""

    type: UpdateFeatureType | UpdateFeatureTypeParam | None

    unit: str | None
