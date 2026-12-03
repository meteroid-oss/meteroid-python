# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .slot_downgrade_policy_enum import (
        SlotDowngradePolicyEnum,
        SlotDowngradePolicyEnumLiteral,
    )
    from .slot_upgrade_policy_enum import (
        SlotUpgradePolicyEnum,
        SlotUpgradePolicyEnumLiteral,
    )


@dataclasses.dataclass(kw_only=True)
class SlotFeeStructure(BaseModel):
    """The `SlotFeeStructure` object."""

    downgrade_policy: SlotDowngradePolicyEnum

    slot_unit_name: str

    type: t.Literal["SLOT"] = "SLOT"

    upgrade_policy: SlotUpgradePolicyEnum


class SlotFeeStructureParam(t.TypedDict):
    """The JSON of :class:`SlotFeeStructure` as a dict, keyed by its JSON names: methods take either."""

    downgrade_policy: SlotDowngradePolicyEnum | SlotDowngradePolicyEnumLiteral

    slot_unit_name: str

    type: t.Literal["SLOT"]

    upgrade_policy: SlotUpgradePolicyEnum | SlotUpgradePolicyEnumLiteral
