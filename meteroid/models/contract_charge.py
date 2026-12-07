# this file is @generated
from __future__ import annotations

import dataclasses
import datetime as _datetime
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .contract_charge_type import ContractChargeType
    from .money import Money


@dataclasses.dataclass(kw_only=True)
class ContractCharge(BaseModel):
    """An amount the subscription's contract bills once, on `date`."""

    amount: Money

    date: _datetime.date
    """The day it is billed: an early-termination fee on the subscription's last day."""

    name: str
    """Its name on the invoice."""

    type: ContractChargeType
