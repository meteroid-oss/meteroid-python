# this file is @generated
import typing as t

from ..serialization import StrEnum


class VersionStatus(StrEnum):
    """Where a version is in its life: `draft`, being written and not sold yet; `active`, the one
    new subscriptions get; `superseded`, published then replaced by a later version, its
    subscriptions keeping it."""

    DRAFT = "draft"
    ACTIVE = "active"
    SUPERSEDED = "superseded"


VersionStatusLiteral: t.TypeAlias = t.Literal["draft", "active", "superseded"]
"""The values of :class:`VersionStatus`, which arguments take as plain strings too."""
