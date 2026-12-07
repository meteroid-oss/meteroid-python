# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .license_delivery import LicenseDelivery, LicenseDeliveryLiteral


@dataclasses.dataclass(kw_only=True)
class CreateLicense(BaseModel):
    """A license to issue to a customer."""

    customer: str | None | Unset = UNSET
    """The customer, by id or external id."""

    delivery: LicenseDelivery | LicenseDeliveryLiteral | str | None | Unset = UNSET
    """`online` when left out."""

    ephemeral_hours: int | None | Unset = UNSET
    """Ephemeral only, and required: each activation's lifetime, 1 to 24 hours."""

    instance_id: str | None | Unset = UNSET
    """Offline only: the installation's id as it reports it, up to 255 characters without
    spaces. The license names it and stays bound to it; without one it is bound to none."""

    metadata: dict[str, str] | None = None
    """Signed into the license as is, for the licensed software to read: at most 20 entries,
    keys of 1 to 64 characters among `a-z`, `0-9`, `_`, `.` and `-`, values up to 256
    characters. Reserved: `environment` only takes `non_production`."""

    subscription: str | None | Unset = UNSET
    """One of the customer's subscriptions, by id or external id: the license is renewed while
    it is paid and carries its plan's entitlements. It must entitle the customer (active or
    in trial)."""

    validity_days: int | None | Unset = UNSET
    """Online: each token's lifetime, 1 to 31 days, 7 by default. Offline: the license's, 1 to
    400 days, 365 by default. Not for an ephemeral license."""


class CreateLicenseParam(t.TypedDict, total=False):
    """The JSON of :class:`CreateLicense` as a dict, keyed by its JSON names: methods take either."""

    customer: str | None
    """The customer, by id or external id."""

    delivery: LicenseDelivery | LicenseDeliveryLiteral | str | None
    """`online` when left out."""

    ephemeral_hours: int | None
    """Ephemeral only, and required: each activation's lifetime, 1 to 24 hours."""

    instance_id: str | None
    """Offline only: the installation's id as it reports it, up to 255 characters without
    spaces. The license names it and stays bound to it; without one it is bound to none."""

    metadata: dict[str, str]
    """Signed into the license as is, for the licensed software to read: at most 20 entries,
    keys of 1 to 64 characters among `a-z`, `0-9`, `_`, `.` and `-`, values up to 256
    characters. Reserved: `environment` only takes `non_production`."""

    subscription: str | None
    """One of the customer's subscriptions, by id or external id: the license is renewed while
    it is paid and carries its plan's entitlements. It must entitle the customer (active or
    in trial)."""

    validity_days: int | None
    """Online: each token's lifetime, 1 to 31 days, 7 by default. Offline: the license's, 1 to
    400 days, 365 by default. Not for an ephemeral license."""
