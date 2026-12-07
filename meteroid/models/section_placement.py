# this file is @generated
import typing as t

from ..serialization import StrEnum


class SectionPlacement(StrEnum):
    """Where a section reads on the document: `before_pricing` or `after_pricing`."""

    BEFORE_PRICING = "before_pricing"
    AFTER_PRICING = "after_pricing"


SectionPlacementLiteral: t.TypeAlias = t.Literal["before_pricing", "after_pricing"]
"""The values of :class:`SectionPlacement`, which arguments take as plain strings too."""
