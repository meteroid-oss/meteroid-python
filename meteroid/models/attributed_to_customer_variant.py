# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class AttributedToCustomerVariant(BaseModel):
    """The `AttributedToCustomerVariant` object."""

    kind: t.Literal["customer"] = "customer"


class AttributedToCustomerVariantParam(t.TypedDict):
    """The JSON of :class:`AttributedToCustomerVariant` as a dict, keyed by its JSON names: methods take either."""

    kind: t.Literal["customer"]
