# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .litellm_rejection import LitellmRejection


@dataclasses.dataclass(kw_only=True)
class LitellmIngestResult(BaseModel):
    """What became of a batch of LiteLLM logging payloads."""

    calls: int
    """The calls billed, each one event per token class with tokens."""

    events: int
    """The events accepted. A copy of an event already received counts: it is ignored when
    stored."""

    ignored: int
    """Payloads with nothing to bill: failed calls, calls LiteLLM answered from its cache, and
    calls with no tokens, units or cost."""

    rejected: list[LitellmRejection]
