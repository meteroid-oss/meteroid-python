# this file is @generated
import typing as t

from ..serialization import StrEnum


class ScheduledChangeType(StrEnum):
    """What a scheduled change does: `plan_change` moves the subscription to another plan, option
    or version; `cancellation` ends it; `amendment` adds or removes charges and add-ons."""

    PLAN_CHANGE = "plan_change"
    CANCELLATION = "cancellation"
    AMENDMENT = "amendment"
    PHASE = "phase"


ScheduledChangeTypeLiteral: t.TypeAlias = t.Literal[
    "plan_change", "cancellation", "amendment", "phase"
]
"""The values of :class:`ScheduledChangeType`, which arguments take as plain strings too."""
