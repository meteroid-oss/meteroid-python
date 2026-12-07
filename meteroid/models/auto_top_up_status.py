# this file is @generated
import typing as t

from ..serialization import StrEnum


class AutoTopUpStatus(StrEnum):
    """Whether automatic top-up charges: `active` charges at the threshold; `disabled` is turned
    off, its terms kept; `suspended` stopped after failed or reversed payments, a price increase
    or a change of the customer's currency, or until the customer confirms terms an operator
    changed."""

    ACTIVE = "active"
    DISABLED = "disabled"
    SUSPENDED = "suspended"


AutoTopUpStatusLiteral: t.TypeAlias = t.Literal["active", "disabled", "suspended"]
"""The values of :class:`AutoTopUpStatus`, which arguments take as plain strings too."""
