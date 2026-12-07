# this file is @generated
import typing as t

from ..serialization import StrEnum


class QuoteChargeOrigin(StrEnum):
    """Where a quote's charge comes from: `plan` its plan's (its price the plan's, overridden or
    discounted); `add_on` an add-on's; `added` added to this quote beside its plan."""

    PLAN = "plan"
    ADD_ON = "add_on"
    ADDED = "added"


QuoteChargeOriginLiteral: t.TypeAlias = t.Literal["plan", "add_on", "added"]
"""The values of :class:`QuoteChargeOrigin`, which arguments take as plain strings too."""
