# this file is @generated
import typing as t

from ..serialization import StrEnum


class AutoTopUpMethod(StrEnum):
    """`fixed` buys `amount` each time the balance falls to the threshold; `to_target` buys back up
    to `target`."""

    FIXED = "fixed"
    TO_TARGET = "to_target"


AutoTopUpMethodLiteral: t.TypeAlias = t.Literal["fixed", "to_target"]
"""The values of :class:`AutoTopUpMethod`, which arguments take as plain strings too."""
