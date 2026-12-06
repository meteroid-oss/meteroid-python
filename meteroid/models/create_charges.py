# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .charge import Charge, ChargeParam
    from .charge_override import ChargeOverride, ChargeOverrideParam


@dataclasses.dataclass(kw_only=True)
class CreateCharges(BaseModel):
    """How a new subscription's charges differ from its plan's."""

    add: t.Sequence[Charge | ChargeParam] | None = None
    """Charges beside the plan's, each with one price in the subscription's currency, 100 at
    most."""

    override: t.Sequence[ChargeOverride | ChargeOverrideParam] | None = None
    """Plan charges at another price, 100 at most."""

    remove: list[str] | None = None
    """Plan charges left out, by product code."""


class CreateChargesParam(t.TypedDict, total=False):
    """The JSON of :class:`CreateCharges` as a dict, keyed by its JSON names: methods take either."""

    add: t.Sequence[Charge | ChargeParam]
    """Charges beside the plan's, each with one price in the subscription's currency, 100 at
    most."""

    override: t.Sequence[ChargeOverride | ChargeOverrideParam]
    """Plan charges at another price, 100 at most."""

    remove: list[str]
    """Plan charges left out, by product code."""
