# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .fixed_quantity import FixedQuantity, FixedQuantityParam
from .managed_quantity_ref import ManagedQuantityRef, ManagedQuantityRefParam
from .metered_quantity import MeteredQuantity, MeteredQuantityParam

Quantity: t.TypeAlias = t.Annotated[
    FixedQuantity | ManagedQuantityRef | MeteredQuantity | UnknownVariant,
    Discriminator(
        "type",
        {
            "fixed": FixedQuantity,
            "managed": ManagedQuantityRef,
            "metered": MeteredQuantity,
        },
    ),
]
"""How many units a charge bills, by `type`: `fixed`, a count set on the plan; `managed`, a
count each subscription holds and changes (seats); `metered`, the usage a metric measures.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

QuantityParam: t.TypeAlias = (
    FixedQuantityParam | ManagedQuantityRefParam | MeteredQuantityParam
)
"""The JSON of a :data:`Quantity` variant as a dict, its `type` naming it: methods take either."""
