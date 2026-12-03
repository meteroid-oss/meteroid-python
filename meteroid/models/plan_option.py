# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .plan_option_id import PlanOptionId


@dataclasses.dataclass(kw_only=True)
class PlanOption(BaseModel):
    """The `PlanOption` object."""

    alias: str
    """The option's handle in the API, kept across plan versions (e.g. `annual`)."""

    hidden: bool
    """Not on the pricing page or in the portal; still sold when named."""

    id: PlanOptionId

    name: str
