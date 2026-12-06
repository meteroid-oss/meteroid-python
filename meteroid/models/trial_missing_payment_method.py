# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .await_payment import AwaitPayment
from .cancel_without_payment_method import CancelWithoutPaymentMethod
from .convert_without_payment_method import ConvertWithoutPaymentMethod
from .switch_without_payment_method import SwitchWithoutPaymentMethod

TrialMissingPaymentMethod: t.TypeAlias = t.Annotated[
    AwaitPayment
    | CancelWithoutPaymentMethod
    | SwitchWithoutPaymentMethod
    | ConvertWithoutPaymentMethod
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "await_payment": AwaitPayment,
            "cancel": CancelWithoutPaymentMethod,
            "switch": SwitchWithoutPaymentMethod,
            "convert": ConvertWithoutPaymentMethod,
        },
    ),
]
"""What a converting trial's end does if the subscription is charged automatically and has no
payment method then: `await_payment`, `cancel`, `switch` or `convert`. A subscription paid by
invoice converts and is invoiced on its terms.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""
