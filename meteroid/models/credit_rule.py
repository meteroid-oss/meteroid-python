# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .at_zero import AtZero, AtZeroLiteral


@dataclasses.dataclass(kw_only=True)
class CreditRule(BaseModel):
    """The rule in effect for usage priced in one credit unit: the version's own, or the one a feature
    counted from the unit sets with its `at_limit` (`allow_and_bill` keeps the version's cap on
    the unit). A customer's wallet can override it."""

    at_zero: AtZero
    """What the usage does once the credit runs out."""

    credit_unit: str
    """The credit unit, by code."""

    cap: Decimal | None = None
    """`allow_and_bill` only: credits invoiced past zero per billing period, then refused;
    absent: no cap."""

    set_by: str | None = None
    """The feature counted from the unit that sets the rule, by code; absent: the version's own."""


class _CreditRuleParamRequired(t.TypedDict):
    at_zero: AtZero | AtZeroLiteral | str
    """What the usage does once the credit runs out."""

    credit_unit: str
    """The credit unit, by code."""


class CreditRuleParam(_CreditRuleParamRequired, total=False):
    """The JSON of :class:`CreditRule` as a dict, keyed by its JSON names: methods take either."""

    cap: Decimal
    """`allow_and_bill` only: credits invoiced past zero per billing period, then refused;
    absent: no cap."""

    set_by: str
    """The feature counted from the unit that sets the rule, by code; absent: the version's own."""
