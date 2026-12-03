# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .extra_recurring_billing_type_enum import (
        ExtraRecurringBillingTypeEnum,
        ExtraRecurringBillingTypeEnumLiteral,
    )


@dataclasses.dataclass(kw_only=True)
class ExtraRecurringFeeStructure(BaseModel):
    """The `ExtraRecurringFeeStructure` object."""

    billing_type: ExtraRecurringBillingTypeEnum

    type: t.Literal["EXTRA_RECURRING"] = "EXTRA_RECURRING"


class ExtraRecurringFeeStructureParam(t.TypedDict):
    """The JSON of :class:`ExtraRecurringFeeStructure` as a dict, keyed by its JSON names: methods take either."""

    billing_type: ExtraRecurringBillingTypeEnum | ExtraRecurringBillingTypeEnumLiteral

    type: t.Literal["EXTRA_RECURRING"]
