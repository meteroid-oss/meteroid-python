# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .json_value import JsonValue, JsonValueParam
from .limit_value import LimitValue, LimitValueParam
from .number_value import NumberValue, NumberValueParam
from .off_value import OffValue, OffValueParam
from .on_value import OnValue, OnValueParam
from .text_value import TextValue, TextValueParam
from .unlimited_value import UnlimitedValue, UnlimitedValueParam

EntitlementValue: t.TypeAlias = t.Annotated[
    OnValue
    | OffValue
    | LimitValue
    | UnlimitedValue
    | NumberValue
    | TextValue
    | JsonValue
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "on": OnValue,
            "off": OffValue,
            "limit": LimitValue,
            "unlimited": UnlimitedValue,
            "number": NumberValue,
            "text": TextValue,
            "json": JsonValue,
        },
    ),
]
"""The value a row gives, of the feature's type. A boolean takes `on` or `off`. A limit takes
`limit`, `unlimited` or `off`: `off` means not entitled at all, while a limit of 0 is
entitled to none. A limit counted from credits takes `on` or `off`: its amount is the
customer's balance. A value feature takes `number`, `text` (also a select's option) or `json`.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

EntitlementValueParam: t.TypeAlias = (
    OnValueParam
    | OffValueParam
    | LimitValueParam
    | UnlimitedValueParam
    | NumberValueParam
    | TextValueParam
    | JsonValueParam
)
"""The JSON of a :data:`EntitlementValue` variant as a dict, its `type` naming it: methods take either."""
