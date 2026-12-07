# this file is @generated
import typing as t

from ..serialization import StrEnum


class DefaultReach(StrEnum):
    """Who a feature's default row reaches: `held`, the customers holding the feature's product
    (every customer for a feature without one); `everyone`, every customer, product held or not.
    Where both reach a customer, the default where held wins."""

    HELD = "held"
    EVERYONE = "everyone"


DefaultReachLiteral: t.TypeAlias = t.Literal["held", "everyone"]
"""The values of :class:`DefaultReach`, which arguments take as plain strings too."""
