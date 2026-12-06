# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .charge import Charge, ChargeParam
    from .charge_override import ChargeOverride, ChargeOverrideParam


@dataclasses.dataclass(kw_only=True)
class ChargeChanges(BaseModel):
    """How an amendment changes the subscription's charges."""

    add: t.Sequence[Charge | ChargeParam] | None = None
    """Charges beside the plan's, each with one price in the subscription's currency."""

    edit: t.Sequence[ChargeOverride | ChargeOverrideParam] | None = None
    """Charges of the subscription at another price."""

    remove: list[str] | None = None
    """Charges removed, by product code."""


class ChargeChangesParam(t.TypedDict, total=False):
    """The JSON of :class:`ChargeChanges` as a dict, keyed by its JSON names: methods take either."""

    add: t.Sequence[Charge | ChargeParam]
    """Charges beside the plan's, each with one price in the subscription's currency."""

    edit: t.Sequence[ChargeOverride | ChargeOverrideParam]
    """Charges of the subscription at another price."""

    remove: list[str]
    """Charges removed, by product code."""
