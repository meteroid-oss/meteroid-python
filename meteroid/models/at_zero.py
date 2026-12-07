# this file is @generated
import typing as t

from ..serialization import StrEnum


class AtZero(StrEnum):
    """What usage priced in a credit unit does once the customer's credit in it runs out, in the
    words of a feature's `at_limit`."""

    DENY_NEW = "deny_new"
    ALLOW_AND_BILL = "allow_and_bill"


AtZeroLiteral: t.TypeAlias = t.Literal["deny_new", "allow_and_bill"]
"""The values of :class:`AtZero`, which arguments take as plain strings too."""
