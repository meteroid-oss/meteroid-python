# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .wallet import Wallet


@dataclasses.dataclass(kw_only=True)
class WalletList(BaseModel):
    """Every wallet of the customer, one per currency or credit unit: a list never paged."""

    data: list[Wallet]
    """The wallets, the customer's own currency first."""
