# this file is @generated
import typing as t

from ..serialization import StrEnum


class PriceLineChange(StrEnum):
    """What a rollout does to one of a subscription's prices."""

    REPRICED = "repriced"
    KEPT = "kept"
    ADDED = "added"
    REMOVED = "removed"


PriceLineChangeLiteral: t.TypeAlias = t.Literal["repriced", "kept", "added", "removed"]
"""The values of :class:`PriceLineChange`, which arguments take as plain strings too."""
