# this file is @generated
import typing as t

from ..serialization import StrEnum


class SpendLimitAction(StrEnum):
    """What the limit's owner wants once it is reached. Meteroid only alerts and reports it: your
    product stops usage, or not."""

    NOTIFY = "notify"
    STOP = "stop"


SpendLimitActionLiteral: t.TypeAlias = t.Literal["notify", "stop"]
"""The values of :class:`SpendLimitAction`, which arguments take as plain strings too."""
