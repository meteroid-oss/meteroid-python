# this file is @generated
import typing as t

from ..serialization import StrEnum


class VatNumberStatus(StrEnum):
    """The VIES check of the VAT number: `pending` (not checked yet), `valid`, `invalid`, or
    `unavailable` (VIES could not answer)."""

    PENDING = "pending"
    VALID = "valid"
    INVALID = "invalid"
    UNAVAILABLE = "unavailable"


VatNumberStatusLiteral: t.TypeAlias = t.Literal[
    "pending", "valid", "invalid", "unavailable"
]
"""The values of :class:`VatNumberStatus`, which arguments take as plain strings too."""
