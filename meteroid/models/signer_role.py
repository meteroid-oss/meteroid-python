# this file is @generated
import typing as t

from ..serialization import StrEnum


class SignerRole(StrEnum):
    """A signature given: `customer` by a recipient, `countersigner` by the seller."""

    CUSTOMER = "customer"
    COUNTERSIGNER = "countersigner"


SignerRoleLiteral: t.TypeAlias = t.Literal["customer", "countersigner"]
"""The values of :class:`SignerRole`, which arguments take as plain strings too."""
