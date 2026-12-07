# this file is @generated
import typing as t

from ..serialization import StrEnum


class CreditsLocked(StrEnum):
    """Why the dashboard does not edit a grant's credits from the grant: they are edited on the
    credit charges."""

    PUBLISHED = "published"
    SEVERAL_CHARGES = "several_charges"
    VARIES = "varies"
    ADD_ON = "add_on"


CreditsLockedLiteral: t.TypeAlias = t.Literal[
    "published", "several_charges", "varies", "add_on"
]
"""The values of :class:`CreditsLocked`, which arguments take as plain strings too."""
