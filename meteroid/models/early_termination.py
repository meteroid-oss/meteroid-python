# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .money import Money
    from .term_cancellation import TermCancellation


@dataclasses.dataclass(kw_only=True)
class EarlyTermination(BaseModel):
    """What ending the contract term early bills, on the final invoice beside the period's charges
    (`documents`)."""

    cancellation: TermCancellation
    """The term's cancellation policy."""

    free_on: date
    """The first day the term lets the subscription end."""

    milestones: Money
    """The milestones of the payment schedule not billed yet, billed on the ending; 0 when
    waived."""

    fee: Money | None = None
    """The early-termination fee billed; absent when the policy bills none or it is waived."""
