# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .attributed_to import AttributedTo, AttributedToParam


@dataclasses.dataclass(kw_only=True)
class PreviewAttribution(BaseModel):
    """An attribution to preview, as an update would set it."""

    attributed_to: AttributedTo | AttributedToParam


class PreviewAttributionParam(t.TypedDict):
    """The JSON of :class:`PreviewAttribution` as a dict, keyed by its JSON names: methods take either."""

    attributed_to: AttributedTo | AttributedToParam
