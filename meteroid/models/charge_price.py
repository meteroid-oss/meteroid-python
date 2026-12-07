# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .cadence import Cadence, CadenceLiteral
    from .credit_grant import CreditGrant, CreditGrantParam
    from .price_credit_unit import PriceCreditUnit, PriceCreditUnitParam
    from .price_model import PriceModel, PriceModelParam


@dataclasses.dataclass(kw_only=True)
class ChargePrice(BaseModel):
    """A price of a charge in an option, a currency and a cadence."""

    currency: str
    """ISO 4217, read upper-case. One price per option, currency and cadence; one cadence per
    option and currency."""

    model: PriceModel
    """How the price turns the charge's quantity into an amount."""

    cadence: Cadence | None = None
    """Monthly when left out."""

    credit_unit: PriceCreditUnit | None = None
    """The credit unit the price's amounts are in; none: money."""

    grant: CreditGrant | None = None
    """A credit pack's grant: what one pack bought gives."""

    option: str | None = None
    """The option's alias, or `*` for every option of the version. An add-on's are `*`."""


class _ChargePriceParamRequired(t.TypedDict):
    currency: str
    """ISO 4217, read upper-case. One price per option, currency and cadence; one cadence per
    option and currency."""

    model: PriceModel | PriceModelParam
    """How the price turns the charge's quantity into an amount."""


class ChargePriceParam(_ChargePriceParamRequired, total=False):
    """The JSON of :class:`ChargePrice` as a dict, keyed by its JSON names: methods take either."""

    cadence: Cadence | CadenceLiteral | str
    """Monthly when left out."""

    credit_unit: PriceCreditUnit | PriceCreditUnitParam | None
    """The credit unit the price's amounts are in; none: money."""

    grant: CreditGrant | CreditGrantParam | None
    """A credit pack's grant: what one pack bought gives."""

    option: str
    """The option's alias, or `*` for every option of the version. An add-on's are `*`."""
