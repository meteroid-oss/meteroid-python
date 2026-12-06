# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .rate_input import RateInput, RateInputParam
    from .rate_removal import RateRemoval, RateRemovalParam


@dataclasses.dataclass(kw_only=True)
class SetRates(BaseModel):
    """Rates set and keys removed together, all from one day (today when left out). Keys not
    listed keep their rates; a repeated batch changes nothing."""

    effective_from: date | None | Unset = UNSET
    """The day the whole batch takes effect; today when left out. Only a key's first rate in a
    currency may start on a past day."""

    rates: t.Sequence[RateInput | RateInputParam] | None = None
    """Rates to set, 5,000 at most."""

    remove: t.Sequence[RateRemoval | RateRemovalParam] | None = None
    """Keys to remove, 5,000 at most."""


class SetRatesParam(t.TypedDict, total=False):
    """The JSON of :class:`SetRates` as a dict, keyed by its JSON names: methods take either."""

    effective_from: date | None
    """The day the whole batch takes effect; today when left out. Only a key's first rate in a
    currency may start on a past day."""

    rates: t.Sequence[RateInput | RateInputParam]
    """Rates to set, 5,000 at most."""

    remove: t.Sequence[RateRemoval | RateRemovalParam]
    """Keys to remove, 5,000 at most."""
