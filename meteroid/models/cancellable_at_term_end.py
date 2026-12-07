# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CancellableAtTermEnd(BaseModel):
    """Cancelled only at the end of a term (a lock-in): an earlier cancellation is refused."""

    type: t.Literal["at_term_end"] = "at_term_end"
    """`at_term_end`: names this variant of `TermCancellation`."""


class CancellableAtTermEndParam(t.TypedDict):
    """The JSON of :class:`CancellableAtTermEnd` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["at_term_end"]
    """`at_term_end`: names this variant of `TermCancellation`."""
