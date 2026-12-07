# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_note_id import CreditNoteId


@dataclasses.dataclass(kw_only=True)
class CreditNoteRef(BaseModel):
    """A credit note named by another resource."""

    id: CreditNoteId
    """The credit note's id."""

    number: str
    """Its credit note number."""
