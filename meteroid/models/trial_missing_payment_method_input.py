# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .await_payment import AwaitPayment, AwaitPaymentParam
from .cancel_without_payment_method import (
    CancelWithoutPaymentMethod,
    CancelWithoutPaymentMethodParam,
)
from .convert_without_payment_method import (
    ConvertWithoutPaymentMethod,
    ConvertWithoutPaymentMethodParam,
)
from .switch_without_payment_method_input import (
    SwitchWithoutPaymentMethodInput,
    SwitchWithoutPaymentMethodInputParam,
)

TrialMissingPaymentMethodInput: t.TypeAlias = t.Annotated[
    AwaitPayment
    | CancelWithoutPaymentMethod
    | SwitchWithoutPaymentMethodInput
    | ConvertWithoutPaymentMethod
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "await_payment": AwaitPayment,
            "cancel": CancelWithoutPaymentMethod,
            "switch": SwitchWithoutPaymentMethodInput,
            "convert": ConvertWithoutPaymentMethod,
        },
    ),
]
"""What a converting trial's end does without a payment method, as written: `switch` names its
plan.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

TrialMissingPaymentMethodInputParam: t.TypeAlias = (
    AwaitPaymentParam
    | CancelWithoutPaymentMethodParam
    | SwitchWithoutPaymentMethodInputParam
    | ConvertWithoutPaymentMethodParam
)
"""The JSON of a :data:`TrialMissingPaymentMethodInput` variant as a dict, its `type` naming it: methods take either."""
