# this file is @generated
import typing as t

from ..serialization import StrEnum


class EntitlementLevel(StrEnum):
    """`FEATURE` follows the feature's level, `CUSTOMER` is across all the customer's resources,
    `TYPE` is per resource of `level_type_id`."""

    FEATURE = "FEATURE"
    CUSTOMER = "CUSTOMER"
    TYPE = "TYPE"


EntitlementLevelLiteral: t.TypeAlias = t.Literal["FEATURE", "CUSTOMER", "TYPE"]
"""The values of :class:`EntitlementLevel`, which arguments take as plain strings too."""
