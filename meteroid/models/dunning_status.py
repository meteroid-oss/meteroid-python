# this file is @generated
import typing as t

from ..serialization import StrEnum


class DunningStatus(StrEnum):
    """Where the retries of an invoice's failed automatic charge stand."""

    RETRYING = "retrying"
    STOPPED = "stopped"
    EXHAUSTED = "exhausted"
    PAUSED = "paused"


DunningStatusLiteral: t.TypeAlias = t.Literal[
    "retrying", "stopped", "exhausted", "paused"
]
"""The values of :class:`DunningStatus`, which arguments take as plain strings too."""
