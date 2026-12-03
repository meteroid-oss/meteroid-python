# this file is @generated
import typing as t

from ..serialization import StrEnum


class WebhookOutSpendLimitAction(StrEnum):
    """What a spend limit's owner wants once it is reached. Meteroid only reports it: your product
    stops usage, or not."""

    NOTIFY = "notify"
    STOP = "stop"


WebhookOutSpendLimitActionLiteral: t.TypeAlias = t.Literal["notify", "stop"]
"""The values of :class:`WebhookOutSpendLimitAction`, which arguments take as plain strings too."""
