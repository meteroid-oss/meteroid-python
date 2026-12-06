# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .fixed_termination_fee import FixedTerminationFee, FixedTerminationFeeParam
from .remaining_term_fee import RemainingTermFee, RemainingTermFeeParam

TerminationFee: t.TypeAlias = t.Annotated[
    FixedTerminationFee | RemainingTermFee | UnknownVariant,
    Discriminator(
        "type",
        {
            "fixed": FixedTerminationFee,
            "percent_of_remaining": RemainingTermFee,
        },
    ),
]
"""The early-termination fee: `fixed`, an amount; `percent_of_remaining`, a percent of the fixed
fees left to the term's end.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

TerminationFeeParam: t.TypeAlias = FixedTerminationFeeParam | RemainingTermFeeParam
"""The JSON of a :data:`TerminationFee` variant as a dict, its `type` naming it: methods take either."""
