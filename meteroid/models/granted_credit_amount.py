# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .cadence import Cadence, CadenceLiteral
    from .credits_locked import CreditsLocked, CreditsLockedLiteral
    from .expiry import Expiry, ExpiryParam


@dataclasses.dataclass(kw_only=True)
class GrantedCreditAmount(BaseModel):
    """What the owner's credit charges of one kind grant of the unit."""

    cadence_varies: bool

    expiry_varies: bool

    paid: bool
    """A price of the charges is not zero: a credit pack, rather than included credits."""

    varies: bool
    """The credits differ between the charge's prices: no single amount."""

    amount: Decimal | None = None
    """Credits, the charges' sum; absent when it varies."""

    cadence: Cadence | None = None
    """How often they are granted, as every price granting them bills; absent for those granted
    once, or when the prices differ (`cadence_varies`)."""

    expires_after: Expiry | None = None
    """When they expire, as every price granting them says; absent when they never expire, or
    when the prices differ (`expiry_varies`)."""

    locked: CreditsLocked | None = None
    """Why the dashboard does not edit them from the grant; absent, it does. Through the API,
    edit the charge."""


class _GrantedCreditAmountParamRequired(t.TypedDict):
    cadence_varies: bool

    expiry_varies: bool

    paid: bool
    """A price of the charges is not zero: a credit pack, rather than included credits."""

    varies: bool
    """The credits differ between the charge's prices: no single amount."""


class GrantedCreditAmountParam(_GrantedCreditAmountParamRequired, total=False):
    """The JSON of :class:`GrantedCreditAmount` as a dict, keyed by its JSON names: methods take either."""

    amount: Decimal | None
    """Credits, the charges' sum; absent when it varies."""

    cadence: Cadence | CadenceLiteral | str | None
    """How often they are granted, as every price granting them bills; absent for those granted
    once, or when the prices differ (`cadence_varies`)."""

    expires_after: Expiry | ExpiryParam | None
    """When they expire, as every price granting them says; absent when they never expire, or
    when the prices differ (`expiry_varies`)."""

    locked: CreditsLocked | CreditsLockedLiteral | str | None
    """Why the dashboard does not edit them from the grant; absent, it does. Through the API,
    edit the charge."""
