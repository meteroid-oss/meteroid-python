# this file is @generated
import typing as t

from ..serialization import StrEnum


class DisabledReason(StrEnum):
    """Why an endpoint receives nothing."""

    MANUAL = "manual"
    AUTO_FAILURES = "auto_failures"
    GONE = "gone"


DisabledReasonLiteral: t.TypeAlias = t.Literal["manual", "auto_failures", "gone"]
"""The values of :class:`DisabledReason`, which arguments take as plain strings too."""
