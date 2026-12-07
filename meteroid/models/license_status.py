# this file is @generated
import typing as t

from ..serialization import StrEnum


class LicenseStatus(StrEnum):
    """Where a license is: `pending`, issued and waiting for an installation to activate it with its
    activation code; `active`, in force; `revoked`, no longer renewed."""

    PENDING = "pending"
    ACTIVE = "active"
    REVOKED = "revoked"


LicenseStatusLiteral: t.TypeAlias = t.Literal["pending", "active", "revoked"]
"""The values of :class:`LicenseStatus`, which arguments take as plain strings too."""
