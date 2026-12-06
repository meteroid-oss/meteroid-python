# this file is @generated
import typing as t

from ..serialization import StrEnum


class GetPlanVersion(StrEnum):
    """The values of `GetPlanVersion`; others are kept as received."""

    ACTIVE = "active"
    DRAFT = "draft"


GetPlanVersionLiteral: t.TypeAlias = t.Literal["active", "draft"]
"""The values of :class:`GetPlanVersion`, which arguments take as plain strings too."""
