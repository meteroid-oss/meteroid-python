# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .cancellable_anytime import CancellableAnytime, CancellableAnytimeParam
from .cancellable_at_term_end import CancellableAtTermEnd, CancellableAtTermEndParam
from .cancellable_with_fee import CancellableWithFee, CancellableWithFeeParam

TermCancellation: t.TypeAlias = t.Annotated[
    CancellableAnytime | CancellableAtTermEnd | CancellableWithFee | UnknownVariant,
    Discriminator(
        "type",
        {
            "anytime": CancellableAnytime,
            "at_term_end": CancellableAtTermEnd,
            "with_fee": CancellableWithFee,
        },
    ),
]
"""When the subscription may be cancelled before its term ends: `anytime`; `at_term_end` only
(a lock-in); `with_fee`, earlier with an early-termination fee. A lock-in or a fee is
Enterprise's full contract terms.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

TermCancellationParam: t.TypeAlias = (
    CancellableAnytimeParam | CancellableAtTermEndParam | CancellableWithFeeParam
)
"""The JSON of a :data:`TermCancellation` variant as a dict, its `type` naming it: methods take either."""
