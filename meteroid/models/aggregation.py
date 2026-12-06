# this file is @generated
import typing as t

from ..serialization import StrEnum


class Aggregation(StrEnum):
    """How a period's events are aggregated into its usage: `count` counts them; `sum`, `mean`,
    `min` and `max` read the numeric `aggregation_key` property; `latest` takes the value of the
    last event; `count_distinct` counts the distinct values of `aggregation_key`."""

    COUNT = "count"
    LATEST = "latest"
    MAX = "max"
    MIN = "min"
    MEAN = "mean"
    SUM = "sum"
    COUNT_DISTINCT = "count_distinct"


AggregationLiteral: t.TypeAlias = t.Literal[
    "count", "latest", "max", "min", "mean", "sum", "count_distinct"
]
"""The values of :class:`Aggregation`, which arguments take as plain strings too."""
