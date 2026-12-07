# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .at_limit import AtLimit, AtLimitLiteral
    from .reset import Reset, ResetParam


@dataclasses.dataclass(kw_only=True)
class Policy(BaseModel):
    """How a limit behaves: when its usage resets and what reaching it does. The feature holds it;
    a `set` row may give one of its own."""

    at_limit: AtLimit

    resets: Reset
    """When the usage counted against the limit starts again from zero. A limit your app counts
    never resets. `billing_cycle` follows the subscription; with none, each calendar month."""

    grace_percent: Decimal | None = None
    """`deny` only: how far past the limit usage is still allowed, a whole percent of the limit
    (`"10"`); `"0"` when left out."""

    threshold_percents: list[str] | None = None
    """Whole percents of the limit at which an alert is sent (`["80", "100"]`), at most 10."""


class _PolicyParamRequired(t.TypedDict):
    at_limit: AtLimit | AtLimitLiteral | str

    resets: Reset | ResetParam
    """When the usage counted against the limit starts again from zero. A limit your app counts
    never resets. `billing_cycle` follows the subscription; with none, each calendar month."""


class PolicyParam(_PolicyParamRequired, total=False):
    """The JSON of :class:`Policy` as a dict, keyed by its JSON names: methods take either."""

    grace_percent: Decimal
    """`deny` only: how far past the limit usage is still allowed, a whole percent of the limit
    (`"10"`); `"0"` when left out."""

    threshold_percents: list[str]
    """Whole percents of the limit at which an alert is sent (`["80", "100"]`), at most 10."""
