# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .feature_kind import FeatureKind, FeatureKindLiteral
    from .feature_value_type import FeatureValueType, FeatureValueTypeLiteral
    from .limit_counted_by import LimitCountedBy, LimitCountedByLiteral
    from .policy import Policy, PolicyParam


@dataclasses.dataclass(kw_only=True)
class UpdateFeatureType(BaseModel):
    """A merge patch of the type's fields that change; the others, sent, must read as they are."""

    counted_by: LimitCountedBy | LimitCountedByLiteral | str | None | Unset = UNSET
    """Fixed."""

    credit_unit: str | None | Unset = UNSET
    """Fixed."""

    higher_is_better: bool | None | Unset = UNSET

    metric: str | None | Unset = UNSET
    """Fixed."""

    options: list[str] | None | Unset = UNSET

    ordered: bool | None | Unset = UNSET

    per_unit_of: str | None | Unset = UNSET
    """`null`: per subscription again."""

    policy: Policy | PolicyParam | None | Unset = UNSET

    type: FeatureKind | FeatureKindLiteral | str | None | Unset = UNSET
    """Fixed."""

    value_type: FeatureValueType | FeatureValueTypeLiteral | str | None | Unset = UNSET
    """Fixed."""


class UpdateFeatureTypeParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateFeatureType` as a dict, keyed by its JSON names: methods take either."""

    counted_by: LimitCountedBy | LimitCountedByLiteral | str | None
    """Fixed."""

    credit_unit: str | None
    """Fixed."""

    higher_is_better: bool | None

    metric: str | None
    """Fixed."""

    options: list[str] | None

    ordered: bool | None

    per_unit_of: str | None
    """`null`: per subscription again."""

    policy: Policy | PolicyParam | None

    type: FeatureKind | FeatureKindLiteral | str | None
    """Fixed."""

    value_type: FeatureValueType | FeatureValueTypeLiteral | str | None
    """Fixed."""
