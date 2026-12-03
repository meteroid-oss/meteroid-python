# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .minimum_commitment_scope import (
        MinimumCommitmentScope,
        MinimumCommitmentScopeParam,
    )


@dataclasses.dataclass(kw_only=True)
class MinimumCommitment(BaseModel):
    """The `MinimumCommitment` object."""

    amount: str
    """Decimal string in the plan currency, e.g. "100.00"."""

    scope: MinimumCommitmentScope


class MinimumCommitmentParam(t.TypedDict):
    """The JSON of :class:`MinimumCommitment` as a dict, keyed by its JSON names: methods take either."""

    amount: str
    """Decimal string in the plan currency, e.g. "100.00"."""

    scope: MinimumCommitmentScope | MinimumCommitmentScopeParam
