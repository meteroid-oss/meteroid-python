# this file is @generated
import typing as t

from ..serialization import StrEnum


class EntitlementEffect(StrEnum):
    """How a row combines with the value below it."""

    SET = "SET"
    ADD = "ADD"
    RAISE_TO = "RAISE_TO"
    CAP_AT = "CAP_AT"


EntitlementEffectLiteral: t.TypeAlias = t.Literal["SET", "ADD", "RAISE_TO", "CAP_AT"]
"""The values of :class:`EntitlementEffect`, which arguments take as plain strings too."""
