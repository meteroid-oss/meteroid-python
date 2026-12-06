# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .quote_countersigner import QuoteCountersigner, QuoteCountersignerParam
    from .quote_recipient import QuoteRecipient, QuoteRecipientParam
    from .signature_level import SignatureLevel, SignatureLevelLiteral


@dataclasses.dataclass(kw_only=True)
class QuoteSigners(BaseModel):
    """Who signs the quote, and how."""

    countersigners: list[QuoteCountersigner] | None = None
    """The seller's signers, after the customer (advanced quoting)."""

    level: SignatureLevel | None = None
    """`simple` when left out; `verified` needs advanced quoting."""

    recipients: list[QuoteRecipient] | None = None
    """The customer's signers: more than one needs advanced quoting."""


class QuoteSignersParam(t.TypedDict, total=False):
    """The JSON of :class:`QuoteSigners` as a dict, keyed by its JSON names: methods take either."""

    countersigners: t.Sequence[QuoteCountersigner | QuoteCountersignerParam]
    """The seller's signers, after the customer (advanced quoting)."""

    level: SignatureLevel | SignatureLevelLiteral | str
    """`simple` when left out; `verified` needs advanced quoting."""

    recipients: t.Sequence[QuoteRecipient | QuoteRecipientParam]
    """The customer's signers: more than one needs advanced quoting."""
