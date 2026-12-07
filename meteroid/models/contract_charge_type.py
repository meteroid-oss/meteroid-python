# this file is @generated
import typing as t

from ..serialization import StrEnum


class ContractChargeType(StrEnum):
    """What a contract bills once: `termination_fee` ending its term early, `milestone` a milestone
    of its payment schedule."""

    TERMINATION_FEE = "termination_fee"
    MILESTONE = "milestone"


ContractChargeTypeLiteral: t.TypeAlias = t.Literal["termination_fee", "milestone"]
"""The values of :class:`ContractChargeType`, which arguments take as plain strings too."""
