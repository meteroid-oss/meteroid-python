# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .country_code import CountryCode


@dataclasses.dataclass(kw_only=True)
class Invitation(BaseModel):
    """Who was invited to onboard an express account, as the platform created it."""

    country: CountryCode | None
    """The organization's country, ISO 3166-1 alpha-2."""

    email: str
    """Who is invited to onboard."""

    organization_name: str | None
    """The organization onboarding creates."""
