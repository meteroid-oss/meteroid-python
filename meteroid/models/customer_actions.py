# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CustomerActions(BaseModel):
    """What the customer may do from the quote's page; each true when left out. Restricting any
    needs advanced quoting."""

    change_requests: bool | None = None

    decline: bool | None = None

    questions: bool | None = None


class CustomerActionsParam(t.TypedDict, total=False):
    """The JSON of :class:`CustomerActions` as a dict, keyed by its JSON names: methods take either."""

    change_requests: bool

    decline: bool

    questions: bool
