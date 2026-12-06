# this file is @generated
import typing as t

from ..serialization import StrEnum


class ChargeOrigin(StrEnum):
    """Where a charge of the subscription comes from: `plan` a charge of its plan, its price the
    plan's or overridden for this subscription; `add_on` one of its add-ons; `amendment` added to
    this subscription beside its plan, at its creation or by an amendment."""

    PLAN = "plan"
    ADD_ON = "add_on"
    AMENDMENT = "amendment"


ChargeOriginLiteral: t.TypeAlias = t.Literal["plan", "add_on", "amendment"]
"""The values of :class:`ChargeOrigin`, which arguments take as plain strings too."""
