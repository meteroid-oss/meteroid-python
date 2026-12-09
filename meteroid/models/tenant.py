# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .tenant_environment import TenantEnvironment
    from .tenant_id import TenantId


@dataclasses.dataclass(kw_only=True)
class Tenant(BaseModel):
    """The tenant: its environment and the currencies it bills in."""

    available_currencies: list[str]
    """The currencies its customers, plans and invoices may be in (ISO 4217)."""

    currency: str
    """Its reporting currency (ISO 4217)."""

    environment: TenantEnvironment

    id: TenantId

    livemode: bool
    """Whether it is live: a `production` environment, whose invoices and payments are real."""

    name: str
