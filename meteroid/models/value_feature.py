# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .feature_value_type import FeatureValueType, FeatureValueTypeLiteral


@dataclasses.dataclass(kw_only=True)
class ValueFeature(BaseModel):
    """A value: a number, a text, one of a select's options, or any JSON."""

    type: t.Literal["value"] = "value"
    """`value`: names this variant of `FeatureType`."""

    value_type: FeatureValueType

    higher_is_better: bool | None = None
    """A number's direction: a higher one is the better grant (true by default)."""

    options: list[str] | None = None
    """A select's options, distinct; one a row still holds cannot be removed."""

    ordered: bool | None = None
    """A select's options rank its grants, the last the best (false by default)."""


class _ValueFeatureParamRequired(t.TypedDict):
    type: t.Literal["value"]
    """`value`: names this variant of `FeatureType`."""

    value_type: FeatureValueType | FeatureValueTypeLiteral | str


class ValueFeatureParam(_ValueFeatureParamRequired, total=False):
    """The JSON of :class:`ValueFeature` as a dict, keyed by its JSON names: methods take either."""

    higher_is_better: bool
    """A number's direction: a higher one is the better grant (true by default)."""

    options: list[str]
    """A select's options, distinct; one a row still holds cannot be removed."""

    ordered: bool
    """A select's options rank its grants, the last the best (false by default)."""
