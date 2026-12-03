# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .credit_caps import CreditCaps, CreditCapsParam
from .credit_exhausted_rule_invoice import (
    CreditExhaustedRuleInvoice,
    CreditExhaustedRuleInvoiceParam,
)
from .credit_exhausted_rule_pause import (
    CreditExhaustedRulePause,
    CreditExhaustedRulePauseParam,
)

CreditExhaustedRule: t.TypeAlias = t.Annotated[
    CreditExhaustedRuleInvoice | CreditExhaustedRulePause | CreditCaps | UnknownVariant,
    Discriminator(
        "type",
        {
            "invoice": CreditExhaustedRuleInvoice,
            "pause": CreditExhaustedRulePause,
            "invoice_up_to": CreditCaps,
        },
    ),
]
"""What usage does once the credit it draws on runs out, for every denomination (currency or
credit unit) the plan charges usage in. A customer's wallet can override it.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

CreditExhaustedRuleParam: t.TypeAlias = (
    CreditExhaustedRuleInvoiceParam | CreditExhaustedRulePauseParam | CreditCapsParam
)
"""The JSON of a :data:`CreditExhaustedRule` variant as a dict, its `type` naming it: methods take either."""
