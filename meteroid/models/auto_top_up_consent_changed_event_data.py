# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_ref import CustomerRef
    from .event_actor import EventActor
    from .wallet import Wallet


@dataclasses.dataclass(kw_only=True)
class AutoTopUpConsentChangedEventData(BaseModel):
    """An automatic top-up was turned on or off, or its terms changed."""

    actor: EventActor

    changed_at: datetime

    currency: str
    """The wallet's currency, or its credit unit's code."""

    customer: CustomerRef

    enabled: bool

    wallet: Wallet
    """The wallet, with its automatic top-up as changed, as `GET
    /customers/{id}/wallets/{wallet}` reads it."""

    configuration_revision: str | None = None

    consent_attested_at: datetime | None = None

    consent_attested_by: EventActor | None = None

    previous_configuration_revision: str | None = None
