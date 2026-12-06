# this file is @generated
import typing as t

from ..serialization import StrEnum


class AcquisitionMotion(StrEnum):
    """How the customer was acquired."""

    SELF_SERVE = "self_serve"
    SALES = "sales"
    PARTNER = "partner"


AcquisitionMotionLiteral: t.TypeAlias = t.Literal["self_serve", "sales", "partner"]
"""The values of :class:`AcquisitionMotion`, which arguments take as plain strings too."""
