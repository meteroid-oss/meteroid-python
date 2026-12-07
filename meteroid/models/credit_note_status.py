# this file is @generated
import typing as t

from ..serialization import StrEnum


class CreditNoteStatus(StrEnum):
    """Where a credit note is: `draft`, not issued yet, its credit not applied; `finalized`, issued,
    its credit applied as its `type` says; `voided`, cancelled."""

    DRAFT = "draft"
    FINALIZED = "finalized"
    VOIDED = "voided"


CreditNoteStatusLiteral: t.TypeAlias = t.Literal["draft", "finalized", "voided"]
"""The values of :class:`CreditNoteStatus`, which arguments take as plain strings too."""
