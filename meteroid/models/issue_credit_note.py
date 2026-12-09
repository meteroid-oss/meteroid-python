# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .credit_note_type import CreditNoteType, CreditNoteTypeLiteral
    from .credited_line import CreditedLine, CreditedLineParam
    from .issued_status import IssuedStatus, IssuedStatusLiteral
    from .refund_input import RefundInput, RefundInputParam


@dataclasses.dataclass(kw_only=True)
class IssueCreditNote(BaseModel):
    """A credit note an operator issues against a finalized invoice."""

    invoice: str
    """The invoice credited, by id."""

    correction: bool | None = None
    """True when it corrects what was billed (days refunded by hand): counted like the notes
    Meteroid issues for changes, so no later change gives it back again; it reads
    `origin: correction`. False (by default), a goodwill credit, `origin: manual`, which caps
    what a later change takes back."""

    custom_properties: dict[str, t.Any] | None | Unset = UNSET
    """Validated against the tenant's credit note custom property definitions."""

    lines: t.Sequence[CreditedLine | CreditedLineParam] | None = None
    """The lines credited; none: every line of the invoice in full."""

    memo: str | None | Unset = UNSET
    """A note printed on it."""

    reason: str | None | Unset = UNSET
    """Why it is issued."""

    refund: RefundInput | RefundInputParam | None | Unset = UNSET
    """With `type: refund` and `status: finalized`: the note's `refunded` amount given back as
    it is issued. Without it, no money moves (`refund_status: not_started`) until it is
    refunded from the dashboard."""

    status: IssuedStatus | IssuedStatusLiteral | None = None
    """`finalized` by default."""

    type: CreditNoteType | CreditNoteTypeLiteral | str | None = None
    """How the credit goes back: to the customer's balance (by default), refunded, or the
    invoice's debt cancelled."""


class _IssueCreditNoteParamRequired(t.TypedDict):
    invoice: str
    """The invoice credited, by id."""


class IssueCreditNoteParam(_IssueCreditNoteParamRequired, total=False):
    """The JSON of :class:`IssueCreditNote` as a dict, keyed by its JSON names: methods take either."""

    correction: bool
    """True when it corrects what was billed (days refunded by hand): counted like the notes
    Meteroid issues for changes, so no later change gives it back again; it reads
    `origin: correction`. False (by default), a goodwill credit, `origin: manual`, which caps
    what a later change takes back."""

    custom_properties: dict[str, t.Any] | None
    """Validated against the tenant's credit note custom property definitions."""

    lines: t.Sequence[CreditedLine | CreditedLineParam]
    """The lines credited; none: every line of the invoice in full."""

    memo: str | None
    """A note printed on it."""

    reason: str | None
    """Why it is issued."""

    refund: RefundInput | RefundInputParam | None
    """With `type: refund` and `status: finalized`: the note's `refunded` amount given back as
    it is issued. Without it, no money moves (`refund_status: not_started`) until it is
    refunded from the dashboard."""

    status: IssuedStatus | IssuedStatusLiteral
    """`finalized` by default."""

    type: CreditNoteType | CreditNoteTypeLiteral | str
    """How the credit goes back: to the customer's balance (by default), refunded, or the
    invoice's debt cancelled."""
