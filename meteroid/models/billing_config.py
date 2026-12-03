# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class BillingConfig(BaseModel):
    """The `BillingConfig` object."""

    billing_cycles: int | None | Unset = UNSET

    net_terms: int | None = None

    period_start_day: int | None | Unset = UNSET


class BillingConfigParam(t.TypedDict, total=False):
    """The JSON of :class:`BillingConfig` as a dict, keyed by its JSON names: methods take either."""

    billing_cycles: int | None

    net_terms: int

    period_start_day: int | None
