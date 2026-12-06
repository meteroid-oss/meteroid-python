# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_ref import CustomerRef
    from .customer_signal_summary import CustomerSignalSummary


@dataclasses.dataclass(kw_only=True)
class CustomerSignalEventData(BaseModel):
    """A customer's built-in signal raised, escalated or resolved."""

    customer: CustomerRef

    signal: CustomerSignalSummary
