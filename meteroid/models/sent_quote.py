# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .quote import Quote
    from .signing_link import SigningLink


@dataclasses.dataclass(kw_only=True)
class SentQuote(BaseModel):
    """A quote sent, with the signing link of each signer emailed."""

    quote: Quote

    signing_links: list[SigningLink]
