# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .all_components_scope import AllComponentsScope, AllComponentsScopeParam
from .components_scope import ComponentsScope, ComponentsScopeParam

MinimumCommitmentInputScope: t.TypeAlias = t.Annotated[
    AllComponentsScope | ComponentsScope | UnknownVariant,
    Discriminator(
        "type",
        {
            "all_components": AllComponentsScope,
            "components": ComponentsScope,
        },
    ),
]
"""Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

MinimumCommitmentInputScopeParam: t.TypeAlias = (
    AllComponentsScopeParam | ComponentsScopeParam
)
"""The JSON of a :data:`MinimumCommitmentInputScope` variant as a dict, its `type` naming it: methods take either."""
