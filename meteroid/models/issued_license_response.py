# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_ref import CustomerRef
    from .license_delivery import LicenseDelivery
    from .license_id import LicenseId
    from .license_status import LicenseStatus
    from .subscription_ref import SubscriptionRef


@dataclasses.dataclass(kw_only=True)
class IssuedLicenseResponse(BaseModel):
    """The license issued, with what delivers it: its activation code (online, ephemeral) or the
    signed license (offline)."""

    auto_issued: bool
    """Issued automatically for a subscription to a plan that issues licenses."""

    created_at: datetime

    customer: CustomerRef

    delivery: LicenseDelivery
    """How it reaches its installation."""

    ephemeral_hours: int | None
    """Ephemeral: the lifetime of the license each activation gets."""

    has_activation_code: bool
    """Whether the activation code can still be read: until activation or revocation (an
    ephemeral license's, until revoked)."""

    id: LicenseId

    instance_id: str | None
    """The installation the license is bound to, once activated or when signed for one."""

    last_refreshed_at: datetime | None
    """When the installation last refreshed it; none before."""

    metadata: dict[str, str]
    """Signed into the license as is."""

    revoked_at: datetime | None
    """Null while not revoked."""

    revoked_immediately: bool
    """Revoked to stop at once: the installation drops its license on its next refresh instead
    of keeping it until it expires."""

    status: LicenseStatus

    subscription: SubscriptionRef | None
    """The subscription it is renewed with and carries the plan's entitlements of; none for a
    license issued to the customer alone."""

    validity_days: int
    """Online: the lifetime of each token the installation refreshes. Offline: the lifetime it
    was signed with."""

    activation_code: str | None = None
    """Online: the one-time code the customer enters in their installation. Ephemeral: the
    reusable code, e.g. a CI secret."""

    offline_license: str | None = None
    """Offline: the signed license (a JWT) to install."""
