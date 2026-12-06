# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .app_count_explain import AppCountExplain
    from .contribution import Contribution
    from .credit_balance_explain import CreditBalanceExplain
    from .deciding_candidate import DecidingCandidate


@dataclasses.dataclass(kw_only=True)
class LevelExplain(BaseModel):
    """How a level's value was made: each row's part, the subscriptions that could decide it, the
    counts your app reported, and a limit counted from credits' balance."""

    app_counts: list[AppCountExplain]

    candidates: list[DecidingCandidate]

    contributions: list[Contribution]

    credit_balance: CreditBalanceExplain | None = None
