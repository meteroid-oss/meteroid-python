# this file is @generated
import typing as t

from ..serialization import StrEnum


class AmountsIn(StrEnum):
    """How events write amounts of money: in whole units (`19.99`), or in the minor unit of the
    subscription's currency, whatever its number of decimals (`1999` is 19.99 USD, 1999 JPY or
    1.999 BHD)."""

    WHOLE_UNITS = "whole_units"
    MINOR_UNITS = "minor_units"


AmountsInLiteral: t.TypeAlias = t.Literal["whole_units", "minor_units"]
"""The values of :class:`AmountsIn`, which arguments take as plain strings too."""
