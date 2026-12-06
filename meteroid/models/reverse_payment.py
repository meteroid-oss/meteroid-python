# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .reversal_kind import ReversalKind, ReversalKindLiteral


@dataclasses.dataclass(kw_only=True)
class ReversePayment(BaseModel):
    """A payment recorded by hand, clawed back."""

    kind: ReversalKind | ReversalKindLiteral | str
    """Why it was clawed back."""

    reason: str | None | Unset = UNSET
    """A free-text reason, kept as the payment's `reversal_reason`."""

    reversed_at: datetime | None | Unset = UNSET
    """When it was clawed back, at most a day ahead; now when left out."""


class _ReversePaymentParamRequired(t.TypedDict):
    kind: ReversalKind | ReversalKindLiteral | str
    """Why it was clawed back."""


class ReversePaymentParam(_ReversePaymentParamRequired, total=False):
    """The JSON of :class:`ReversePayment` as a dict, keyed by its JSON names: methods take either."""

    reason: str | None
    """A free-text reason, kept as the payment's `reversal_reason`."""

    reversed_at: datetime | None
    """When it was clawed back, at most a day ahead; now when left out."""
