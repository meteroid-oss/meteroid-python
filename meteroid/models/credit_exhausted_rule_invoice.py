# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CreditExhaustedRuleInvoice(BaseModel):
    """Usage beyond the credit is invoiced."""

    type: t.Literal["invoice"] = "invoice"


class CreditExhaustedRuleInvoiceParam(t.TypedDict):
    """The JSON of :class:`CreditExhaustedRuleInvoice` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["invoice"]
