# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class UpdateCreditNote(BaseModel):
    """A JSON merge patch of a credit note: its custom properties."""

    custom_properties: dict[str, t.Any] | None | Unset = UNSET
    """Merged into the note's: a key sent `null` is removed. Validated against the tenant's credit
    note custom property definitions."""


class UpdateCreditNoteParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateCreditNote` as a dict, keyed by its JSON names: methods take either."""

    custom_properties: dict[str, t.Any] | None
    """Merged into the note's: a key sent `null` is removed. Validated against the tenant's credit
    note custom property definitions."""
