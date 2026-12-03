# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .country_code import CountryCode


@dataclasses.dataclass(kw_only=True)
class Address(BaseModel):
    """The `Address` object."""

    city: str | None = None

    country: CountryCode | None = None

    line1: str | None = None

    line2: str | None = None

    state: str | None = None

    zip_code: str | None = None


class AddressParam(t.TypedDict, total=False):
    """The JSON of :class:`Address` as a dict, keyed by its JSON names: methods take either."""

    city: str | None

    country: CountryCode | None

    line1: str | None

    line2: str | None

    state: str | None

    zip_code: str | None
