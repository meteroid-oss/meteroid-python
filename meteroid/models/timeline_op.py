# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .timeline_op_add_add_on_variant import (
    TimelineOpAddAddOnVariant,
    TimelineOpAddAddOnVariantParam,
)
from .timeline_op_add_discount_variant import (
    TimelineOpAddDiscountVariant,
    TimelineOpAddDiscountVariantParam,
)
from .timeline_op_remove_variant import (
    TimelineOpRemoveVariant,
    TimelineOpRemoveVariantParam,
)
from .timeline_op_set_phases_variant import (
    TimelineOpSetPhasesVariant,
    TimelineOpSetPhasesVariantParam,
)
from .timeline_op_set_term_variant import (
    TimelineOpSetTermVariant,
    TimelineOpSetTermVariantParam,
)

TimelineOp: t.TypeAlias = t.Annotated[
    TimelineOpSetPhasesVariant
    | TimelineOpAddAddOnVariant
    | TimelineOpAddDiscountVariant
    | TimelineOpRemoveVariant
    | TimelineOpSetTermVariant
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "set_phases": TimelineOpSetPhasesVariant,
            "add_add_on": TimelineOpAddAddOnVariant,
            "add_discount": TimelineOpAddDiscountVariant,
            "remove": TimelineOpRemoveVariant,
            "set_term": TimelineOpSetTermVariant,
        },
    ),
]
"""One edit of a batch, applied in order; the first refused refuses the batch.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

TimelineOpParam: t.TypeAlias = (
    TimelineOpSetPhasesVariantParam
    | TimelineOpAddAddOnVariantParam
    | TimelineOpAddDiscountVariantParam
    | TimelineOpRemoveVariantParam
    | TimelineOpSetTermVariantParam
)
"""The JSON of a :data:`TimelineOp` variant as a dict, its `type` naming it: methods take either."""
