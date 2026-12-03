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
    from .country_code import CountryCode
    from .customer_id import CustomerId
    from .onboarding_link_response import OnboardingLinkResponse
    from .onboarding_mode import OnboardingMode
    from .organization_id import OrganizationId
    from .tenant_id import TenantId


@dataclasses.dataclass(kw_only=True)
class CreateConnectedAccountResponse(BaseModel):
    """The created account (same fields as `ConnectedAccount`) plus its onboarding link."""

    connected_organization_id: OrganizationId | None
    """For express accounts in pending status, this may be None until onboarding completes"""

    connected_tenant_id: TenantId | None
    """Tenant ID for express accounts (single-tenant). None for standard accounts (use tenant header)."""

    connection_type: ConnectionType

    created_at: datetime

    id: ConnectedAccountId

    onboarding_mode: OnboardingMode

    platform_customer_id: CustomerId | None

    platform_organization_id: OrganizationId

    status: ConnectionStatus

    onboarding_link: OnboardingLinkResponse

    metadata: t.Any = None

    onboarding_completed_at: datetime | None = None

    pending_country: CountryCode | None = None
    """Country code for the organization to be created (express flow only)"""

    pending_email: str | None = None
    """Email of the user being invited (express flow only)"""

    pending_organization_name: str | None = None
    """Name of the organization to be created (express flow only)"""

    revoked_at: datetime | None = None
