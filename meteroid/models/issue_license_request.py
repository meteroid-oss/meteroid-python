# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class IssueLicenseRequest(BaseModel):
    """The `IssueLicenseRequest` object."""

    customer_id: str
    """Customer ID or alias"""

    ephemeral_hours: int | None | Unset = UNSET
    """Ephemeral, for CI and other short-lived installations: the activation code can be used
    by any number of installations, each gets one license of this many hours (1 to 24), never
    renewed. Not with `offline` or `validity_days`."""

    instance_id: str | None | Unset = UNSET
    """Offline only. The installation's id as it reports it, up to 255 characters without
    spaces: the license names it (`aud`) and stays bound to it. Without one, the license is
    not tied to an installation."""

    metadata: dict[str, str] | None = None
    """Signed into the license as is, for the licensed software to read: at most 20 entries,
    keys of 1 to 64 characters among `a-z`, `0-9`, `_`, `.` and `-`, values up to 256
    characters. Reserved: `environment` only takes `non_production`."""

    offline: bool | None = None
    """Delivers the license at once as a signed offline license, for an installation that
    can't reach the license server: no activation code, no refresh. Default: false."""

    subscription_id: str | None | Unset = UNSET
    """Ties the license to this subscription of the customer: it is renewed while the
    subscription is paid, and carries its plan's entitlements."""

    validity_days: int | None | Unset = UNSET
    """Online: lifetime of each license token the installation refreshes, 1 to 31 days.
    Default: 7. Offline: lifetime of the signed license, 1 to 400 days. Default: 365."""


class _IssueLicenseRequestParamRequired(t.TypedDict):
    customer_id: str
    """Customer ID or alias"""


class IssueLicenseRequestParam(_IssueLicenseRequestParamRequired, total=False):
    """The JSON of :class:`IssueLicenseRequest` as a dict, keyed by its JSON names: methods take either."""

    ephemeral_hours: int | None
    """Ephemeral, for CI and other short-lived installations: the activation code can be used
    by any number of installations, each gets one license of this many hours (1 to 24), never
    renewed. Not with `offline` or `validity_days`."""

    instance_id: str | None
    """Offline only. The installation's id as it reports it, up to 255 characters without
    spaces: the license names it (`aud`) and stays bound to it. Without one, the license is
    not tied to an installation."""

    metadata: dict[str, str]
    """Signed into the license as is, for the licensed software to read: at most 20 entries,
    keys of 1 to 64 characters among `a-z`, `0-9`, `_`, `.` and `-`, values up to 256
    characters. Reserved: `environment` only takes `non_production`."""

    offline: bool
    """Delivers the license at once as a signed offline license, for an installation that
    can't reach the license server: no activation code, no refresh. Default: false."""

    subscription_id: str | None
    """Ties the license to this subscription of the customer: it is renewed while the
    subscription is paid, and carries its plan's entitlements."""

    validity_days: int | None
    """Online: lifetime of each license token the installation refreshes, 1 to 31 days.
    Default: 7. Offline: lifetime of the signed license, 1 to 400 days. Default: 365."""
