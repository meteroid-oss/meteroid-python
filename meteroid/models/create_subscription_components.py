# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .component_override import ComponentOverride, ComponentOverrideParam
    from .component_parameterization import (
        ComponentParameterization,
        ComponentParameterizationParam,
    )
    from .extra_component import ExtraComponent, ExtraComponentParam
    from .price_component_id import PriceComponentId


@dataclasses.dataclass(kw_only=True)
class CreateSubscriptionComponents(BaseModel):
    """The `CreateSubscriptionComponents` object."""

    extra_components: (
        t.Sequence[ExtraComponent | ExtraComponentParam] | None | Unset
    ) = UNSET

    overridden_components: (
        t.Sequence[ComponentOverride | ComponentOverrideParam] | None | Unset
    ) = UNSET

    parameterized_components: (
        t.Sequence[ComponentParameterization | ComponentParameterizationParam]
        | None
        | Unset
    ) = UNSET

    remove_components: list[PriceComponentId] | None | Unset = UNSET


class CreateSubscriptionComponentsParam(t.TypedDict, total=False):
    """The JSON of :class:`CreateSubscriptionComponents` as a dict, keyed by its JSON names: methods take either."""

    extra_components: t.Sequence[ExtraComponent | ExtraComponentParam] | None

    overridden_components: t.Sequence[ComponentOverride | ComponentOverrideParam] | None

    parameterized_components: (
        t.Sequence[ComponentParameterization | ComponentParameterizationParam] | None
    )

    remove_components: list[PriceComponentId] | None
