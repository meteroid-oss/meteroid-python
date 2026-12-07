# this file is @generated
import typing as t

from ..serialization import StrEnum


class RateCardChangeKind(StrEnum):
    """What a change of a rate card was: `created`, `rates_set` (a batch of rates and removals),
    `updated` (renamed, or what unmatched usage does changed), `archived` or `unarchived`."""

    CREATED = "created"
    RATES_SET = "rates_set"
    UPDATED = "updated"
    ARCHIVED = "archived"
    UNARCHIVED = "unarchived"


RateCardChangeKindLiteral: t.TypeAlias = t.Literal[
    "created", "rates_set", "updated", "archived", "unarchived"
]
"""The values of :class:`RateCardChangeKind`, which arguments take as plain strings too."""
