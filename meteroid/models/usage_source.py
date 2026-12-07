# this file is @generated
import typing as t

from ..serialization import StrEnum


class UsageSource(StrEnum):
    """Where the usage came from: `read` when checking, or `live`: kept up to date as usage events
    arrive (a plan feature). A credit balance read is the balance as invoiced, before the usage
    not invoiced yet; a live one takes that usage out."""

    READ = "read"
    LIVE = "live"


UsageSourceLiteral: t.TypeAlias = t.Literal["read", "live"]
"""The values of :class:`UsageSource`, which arguments take as plain strings too."""
