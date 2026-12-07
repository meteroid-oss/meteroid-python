# this file is @generated
import typing as t

from ..serialization import StrEnum


class CheckHint(StrEnum):
    """Why an answer may not be the one meant, for a person to act on."""

    RESOURCE_OMITTED = "resource_omitted"


CheckHintLiteral: t.TypeAlias = t.Literal["resource_omitted"]
"""The values of :class:`CheckHint`, which arguments take as plain strings too."""
