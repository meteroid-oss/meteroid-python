# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .country_code import CountryCode
    from .onboarding_mode import OnboardingMode, OnboardingModeLiteral


@dataclasses.dataclass(kw_only=True)
class CreateConnectedAccount(BaseModel):
    """An express account to create, pending until its owner onboards."""

    country: CountryCode | None | Unset = UNSET
    """The organization's country, ISO 3166-1 alpha-2."""

    email: str | None | Unset = UNSET
    """Who is invited to onboard; a platform has one pending account per email."""

    metadata: dict[str, t.Any] | None | Unset = UNSET
    """A JSON object of the platform's own, read back on the account."""

    mode: OnboardingMode | OnboardingModeLiteral | str | None | Unset = UNSET
    """`express` (the platform's API key acts for it) when left out, or `full` (its owner also
    signs in)."""

    organization_name: str | None | Unset = UNSET
    """The organization onboarding creates."""

    redirect_url: str | None | Unset = UNSET
    """Where the onboarding page links back to: an absolute http(s) URL."""


class CreateConnectedAccountParam(t.TypedDict, total=False):
    """The JSON of :class:`CreateConnectedAccount` as a dict, keyed by its JSON names: methods take either."""

    country: CountryCode | None
    """The organization's country, ISO 3166-1 alpha-2."""

    email: str | None
    """Who is invited to onboard; a platform has one pending account per email."""

    metadata: dict[str, t.Any] | None
    """A JSON object of the platform's own, read back on the account."""

    mode: OnboardingMode | OnboardingModeLiteral | str | None
    """`express` (the platform's API key acts for it) when left out, or `full` (its owner also
    signs in)."""

    organization_name: str | None
    """The organization onboarding creates."""

    redirect_url: str | None
    """Where the onboarding page links back to: an absolute http(s) URL."""
