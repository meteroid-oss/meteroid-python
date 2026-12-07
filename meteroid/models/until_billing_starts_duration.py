# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class UntilBillingStartsDuration(BaseModel):
    """Until billing starts: a free trial's days."""

    type: t.Literal["until_billing_starts"] = "until_billing_starts"
    """`until_billing_starts`: names this variant of `Duration`."""


class UntilBillingStartsDurationParam(t.TypedDict):
    """The JSON of :class:`UntilBillingStartsDuration` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["until_billing_starts"]
    """`until_billing_starts`: names this variant of `Duration`."""
