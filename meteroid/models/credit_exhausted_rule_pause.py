# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CreditExhaustedRulePause(BaseModel):
    """Access checks refuse usage once the credit the subscription can spend is used up."""

    type: t.Literal["pause"] = "pause"


class CreditExhaustedRulePauseParam(t.TypedDict):
    """The JSON of :class:`CreditExhaustedRulePause` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["pause"]
