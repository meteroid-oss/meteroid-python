# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .country_code import CountryCode


@dataclasses.dataclass(kw_only=True)
class Address(BaseModel):
    """A postal address; every part may be left out."""

    city: str | None = None
    """The city or locality."""

    country: CountryCode | None = None
    """ISO 3166-1 alpha-2."""

    line1: str | None = None
    """The street and number."""

    line2: str | None = None
    """The rest of the street address: a building, a suite, a floor."""

    postal_code: str | None = None
    """The postal or ZIP code."""

    state: str | None = None
    """State, province or region."""


class AddressParam(t.TypedDict, total=False):
    """The JSON of :class:`Address` as a dict, keyed by its JSON names: methods take either."""

    city: str | None
    """The city or locality."""

    country: CountryCode | None
    """ISO 3166-1 alpha-2."""

    line1: str | None
    """The street and number."""

    line2: str | None
    """The rest of the street address: a building, a suite, a floor."""

    postal_code: str | None
    """The postal or ZIP code."""

    state: str | None
    """State, province or region."""
