# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .section_placement import SectionPlacement, SectionPlacementLiteral


@dataclasses.dataclass(kw_only=True)
class QuoteSection(BaseModel):
    """A free-text block of the document, in Markdown."""

    body: str

    title: str

    placement: SectionPlacement | None = None


class _QuoteSectionParamRequired(t.TypedDict):
    body: str

    title: str


class QuoteSectionParam(_QuoteSectionParamRequired, total=False):
    """The JSON of :class:`QuoteSection` as a dict, keyed by its JSON names: methods take either."""

    placement: SectionPlacement | SectionPlacementLiteral | str
