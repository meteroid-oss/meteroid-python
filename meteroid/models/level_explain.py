# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .app_count_explain import AppCountExplain
    from .credit_balance_explain import CreditBalanceExplain
    from .deciding_candidate import DecidingCandidate
    from .entitlement_contribution import EntitlementContribution


@dataclasses.dataclass(kw_only=True)
class LevelExplain(BaseModel):
    """The `LevelExplain` object."""

    app_counts: list[AppCountExplain]

    candidates: list[DecidingCandidate]

    contributions: list[EntitlementContribution]

    credit_balance: CreditBalanceExplain | None = None
