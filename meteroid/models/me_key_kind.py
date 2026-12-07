# this file is @generated
import typing as t

from ..serialization import StrEnum


class MeKeyKind(StrEnum):
    """`secret_key`: an API key."""

    SECRET_KEY = "secret_key"


MeKeyKindLiteral: t.TypeAlias = t.Literal["secret_key"]
"""The values of :class:`MeKeyKind`, which arguments take as plain strings too."""
