# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .connected_account_id import ConnectedAccountId
    from .connection_status import ConnectionStatus
    from .connection_type import ConnectionType
    from .customer_ref import CustomerRef
    from .invitation import Invitation
    from .onboarding_link import OnboardingLink
    from .onboarding_mode import OnboardingMode
    from .organization_id import OrganizationId
    from .tenant_id import TenantId


@dataclasses.dataclass(kw_only=True)
class CreatedConnectedAccount(BaseModel):
    """The account created, pending, with the link its owner onboards with."""

    connected_organization: OrganizationId | None
    """The organization the account is, once onboarded."""

    connected_tenant: TenantId | None
    """An express account's tenant. A standard account's tenant is named per request
    (`x-meteroid-tenant`), its first one by default."""

    created_at: datetime

    id: ConnectedAccountId

    invitation: Invitation | None
    """An express account's invitation; none for a standard account."""

    metadata: dict[str, t.Any] | None
    """The platform's own JSON object."""

    onboarding_completed_at: datetime | None
    """Null until the account is onboarded."""

    onboarding_mode: OnboardingMode
    """`express`: the platform's API key acts for it, no user signs in; `full`: its owner also
    signs in."""

    platform_customer: CustomerRef | None
    """The customer the platform bills the account as, in the platform's own tenant."""

    revoked_at: datetime | None
    """When it was disconnected; none while connected."""

    status: ConnectionStatus
    """`pending` until onboarded, `active` while the platform may act for it, `revoked` once
    disconnected, `suspended` while access is suspended."""

    type: ConnectionType
    """`express`: created and onboarded by the platform; `standard`: an organization that
    authorized the platform through OAuth."""

    onboarding_link: OnboardingLink
    """The link its owner onboards with, answered this once."""
