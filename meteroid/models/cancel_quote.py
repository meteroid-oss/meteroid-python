# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class CancelQuote(BaseModel):
    """The `CancelQuote` object."""

    reason: str | None | Unset = UNSET


class CancelQuoteParam(t.TypedDict, total=False):
    """The JSON of :class:`CancelQuote` as a dict, keyed by its JSON names: methods take either."""

    reason: str | None
