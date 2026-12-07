# this file is @generated
import typing as t

from ..serialization import StrEnum


class LicenseCondition(StrEnum):
    """Where a license stands on the process that answered."""

    LICENSED = "licensed"
    UNLICENSED = "unlicensed"
    EXPIRED = "expired"
    WITHDRAWN = "withdrawn"
    REJECTED = "rejected"


LicenseConditionLiteral: t.TypeAlias = t.Literal[
    "licensed", "unlicensed", "expired", "withdrawn", "rejected"
]
"""The values of :class:`LicenseCondition`, which arguments take as plain strings too."""
