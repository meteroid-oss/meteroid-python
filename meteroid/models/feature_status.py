# this file is @generated
import typing as t

from ..serialization import StrEnum


class FeatureStatus(StrEnum):
    """Where a feature is: `active`, entitling as its rows say; `disabled`, entitling no one, its
    rows kept; `archived`, hidden with its rows until unarchived, its code free for another
    feature."""

    ACTIVE = "active"
    DISABLED = "disabled"
    ARCHIVED = "archived"


FeatureStatusLiteral: t.TypeAlias = t.Literal["active", "disabled", "archived"]
"""The values of :class:`FeatureStatus`, which arguments take as plain strings too."""
