# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .feature_value_type import FeatureValueType, FeatureValueTypeLiteral


@dataclasses.dataclass(kw_only=True)
class FeatureValueSpec(BaseModel):
    """What a `VALUE` feature holds."""

    type: FeatureValueType

    higher_is_better: bool | None = None
    """Numbers: which way is better, for Raise to and Cap at."""

    options: list[str] | None = None
    """Select: the allowed values, worst first when `ordered`."""

    ordered: bool | None = None


class _FeatureValueSpecParamRequired(t.TypedDict):
    type: FeatureValueType | FeatureValueTypeLiteral


class FeatureValueSpecParam(_FeatureValueSpecParamRequired, total=False):
    """The JSON of :class:`FeatureValueSpec` as a dict, keyed by its JSON names: methods take either."""

    higher_is_better: bool | None
    """Numbers: which way is better, for Raise to and Cap at."""

    options: list[str]
    """Select: the allowed values, worst first when `ordered`."""

    ordered: bool
