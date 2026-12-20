# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .payment_method_setup_type import (
        PaymentMethodSetupType,
        PaymentMethodSetupTypeLiteral,
    )


@dataclasses.dataclass(kw_only=True)
class PaymentMethodSetupInput(BaseModel):
    """The `PaymentMethodSetupInput` object."""

    return_url: str
    """Your page the customer comes back to, with
    `meteroid_status=succeeded|processing|failed|canceled`. A hint for your UI: confirm with
    the payment methods' list or a webhook."""

    type: PaymentMethodSetupType | PaymentMethodSetupTypeLiteral | str


class PaymentMethodSetupInputParam(t.TypedDict):
    """The JSON of :class:`PaymentMethodSetupInput` as a dict, keyed by its JSON names: methods take either."""

    return_url: str
    """Your page the customer comes back to, with
    `meteroid_status=succeeded|processing|failed|canceled`. A hint for your UI: confirm with
    the payment methods' list or a webhook."""

    type: PaymentMethodSetupType | PaymentMethodSetupTypeLiteral | str
