# this file is @generated
import typing as t

from ..serialization import StrEnum


class Direction(StrEnum):
    """Which way a change goes: `downgrade` when any part of it gets less (a cheaper fee, less
    credit, a shorter cadence, fewer seats, a lower level; a cancellation is one); `upgrade` when
    a part gets more and none less; `lateral` when none changes either way."""

    UPGRADE = "upgrade"
    DOWNGRADE = "downgrade"
    LATERAL = "lateral"


DirectionLiteral: t.TypeAlias = t.Literal["upgrade", "downgrade", "lateral"]
"""The values of :class:`Direction`, which arguments take as plain strings too."""
