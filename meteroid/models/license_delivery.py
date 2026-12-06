# this file is @generated
import typing as t

from ..serialization import StrEnum


class LicenseDelivery(StrEnum):
    """How a license reaches its installation: `online`, activated once with a one-time code then
    refreshed by the installation; `offline`, signed at once for an air-gapped installation, never
    refreshed; `ephemeral`, a reusable code for CI and other short-lived installations, each
    activation getting a license of `ephemeral_hours`."""

    ONLINE = "online"
    OFFLINE = "offline"
    EPHEMERAL = "ephemeral"


LicenseDeliveryLiteral: t.TypeAlias = t.Literal["online", "offline", "ephemeral"]
"""The values of :class:`LicenseDelivery`, which arguments take as plain strings too."""
