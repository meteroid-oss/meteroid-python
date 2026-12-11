# this file is @generated
import typing as t

from ..serialization import StrEnum


class MetricMeasure(StrEnum):
    """What a metric's usage is: a quantity, or an amount of money in the subscription's currency.
    The portal and pricing pages show money as amounts; a percentage or a price from events bills
    the sum as an amount either way."""

    QUANTITY = "quantity"
    MONEY = "money"


MetricMeasureLiteral: t.TypeAlias = t.Literal["quantity", "money"]
"""The values of :class:`MetricMeasure`, which arguments take as plain strings too."""
