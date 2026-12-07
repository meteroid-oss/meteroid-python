# this file is @generated
import typing as t

from ..serialization import StrEnum


class SigningKeyStatus(StrEnum):
    """A signing key's state: `active`, it signs new licenses; `retired`, rotated out and still
    published in the JWKS so the licenses it signed keep verifying."""

    ACTIVE = "active"
    RETIRED = "retired"


SigningKeyStatusLiteral: t.TypeAlias = t.Literal["active", "retired"]
"""The values of :class:`SigningKeyStatus`, which arguments take as plain strings too."""
