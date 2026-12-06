# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .entitlement_input import EntitlementInput, EntitlementInputParam
    from .feature_type import FeatureType, FeatureTypeParam


@dataclasses.dataclass(kw_only=True)
class CreateFeature(BaseModel):
    """A feature to create, with its default rows."""

    code: str
    """Lowercase letters, digits, `-` and `_`, starting with a letter or a digit; at most 128."""

    name: str

    type: FeatureType | FeatureTypeParam

    applies_per: str | None | Unset = UNSET
    """A resource type, by code or id, for a value per resource (per site); none: the customer
    as a whole."""

    custom_properties: dict[str, t.Any] | None | Unset = UNSET
    """Values of the tenant's feature properties, by key, checked against their definitions
    (`GET /custom-property-definitions`)."""

    defaults: t.Sequence[EntitlementInput | EntitlementInputParam] | None = None
    """The default rows, each naming this feature (its code), before any plan applies: where
    its product is held, or for every customer with `reach: everyone`."""

    description: str | None | Unset = UNSET

    group: str | None | Unset = UNSET
    """Features of one product sharing a group are listed together, as one row; at most 64
    characters."""

    product: str | None | Unset = UNSET
    """The product it belongs to, by code or id; none: every product's."""

    unit: str | None | Unset = UNSET
    """A number's or a limit's."""


class _CreateFeatureParamRequired(t.TypedDict):
    code: str
    """Lowercase letters, digits, `-` and `_`, starting with a letter or a digit; at most 128."""

    name: str

    type: FeatureType | FeatureTypeParam


class CreateFeatureParam(_CreateFeatureParamRequired, total=False):
    """The JSON of :class:`CreateFeature` as a dict, keyed by its JSON names: methods take either."""

    applies_per: str | None
    """A resource type, by code or id, for a value per resource (per site); none: the customer
    as a whole."""

    custom_properties: dict[str, t.Any] | None
    """Values of the tenant's feature properties, by key, checked against their definitions
    (`GET /custom-property-definitions`)."""

    defaults: t.Sequence[EntitlementInput | EntitlementInputParam]
    """The default rows, each naming this feature (its code), before any plan applies: where
    its product is held, or for every customer with `reach: everyone`."""

    description: str | None

    group: str | None
    """Features of one product sharing a group are listed together, as one row; at most 64
    characters."""

    product: str | None
    """The product it belongs to, by code or id; none: every product's."""

    unit: str | None
    """A number's or a limit's."""
