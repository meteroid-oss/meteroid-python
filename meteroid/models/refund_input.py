# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .refund_method import RefundMethod, RefundMethodLiteral


@dataclasses.dataclass(kw_only=True)
class RefundInput(BaseModel):
    """The refund a `type: refund` note makes as it is issued."""

    method: RefundMethod | RefundMethodLiteral

    payment: str | None | Unset = UNSET
    """The invoice's payment refunded (`pay_…`, from the invoice's `payments`); by default its
    only settled payment the method can refund. Required when it has several."""

    reference: str | None | Unset = UNSET
    """For `external`: the transfer's reference."""


class _RefundInputParamRequired(t.TypedDict):
    method: RefundMethod | RefundMethodLiteral


class RefundInputParam(_RefundInputParamRequired, total=False):
    """The JSON of :class:`RefundInput` as a dict, keyed by its JSON names: methods take either."""

    payment: str | None
    """The invoice's payment refunded (`pay_…`, from the invoice's `payments`); by default its
    only settled payment the method can refund. Required when it has several."""

    reference: str | None
    """For `external`: the transfer's reference."""
