# this file is @generated
import typing as t

from ..serialization import StrEnum


class CreditNoteOrigin(StrEnum):
    """Who issued it, and why: `manual`, an operator's goodwill credit; `correction`, an operator
    correcting what was billed; `amendment`, `plan_change` and `cancellation`, Meteroid for a
    subscription change it settled; `late_pack`, a credit pack billed late, given back;
    `unapplied_change`, a scheduled change that did not apply, given back; `void`, its invoice
    voided."""

    MANUAL = "manual"
    AMENDMENT = "amendment"
    PLAN_CHANGE = "plan_change"
    CANCELLATION = "cancellation"
    LATE_PACK = "late_pack"
    UNAPPLIED_CHANGE = "unapplied_change"
    VOID = "void"
    CORRECTION = "correction"


CreditNoteOriginLiteral: t.TypeAlias = t.Literal[
    "manual",
    "amendment",
    "plan_change",
    "cancellation",
    "late_pack",
    "unapplied_change",
    "void",
    "correction",
]
"""The values of :class:`CreditNoteOrigin`, which arguments take as plain strings too."""
