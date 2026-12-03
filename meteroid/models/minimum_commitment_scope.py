# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .all_components_scope import AllComponentsScope, AllComponentsScopeParam
from .products_scope import ProductsScope, ProductsScopeParam

MinimumCommitmentScope: t.TypeAlias = t.Annotated[
    AllComponentsScope | ProductsScope | UnknownVariant,
    Discriminator(
        "type",
        {
            "all_components": AllComponentsScope,
            "products": ProductsScope,
        },
    ),
]
"""Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

MinimumCommitmentScopeParam: t.TypeAlias = AllComponentsScopeParam | ProductsScopeParam
"""The JSON of a :data:`MinimumCommitmentScope` variant as a dict, its `type` naming it: methods take either."""
