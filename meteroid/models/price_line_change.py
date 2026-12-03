# this file is @generated
import typing as t

from ..serialization import StrEnum


class PriceLineChange(StrEnum):
    """What a rollout does to one of a subscription's prices."""

    REPRICED = "REPRICED"
    KEPT = "KEPT"
    ADDED = "ADDED"
    REMOVED = "REMOVED"


PriceLineChangeLiteral: t.TypeAlias = t.Literal["REPRICED", "KEPT", "ADDED", "REMOVED"]
"""The values of :class:`PriceLineChange`, which arguments take as plain strings too."""
