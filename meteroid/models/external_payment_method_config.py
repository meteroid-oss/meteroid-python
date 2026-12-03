# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class ExternalPaymentMethodConfig(BaseModel):
    """The `ExternalPaymentMethodConfig` object."""

    type: t.Literal["external"] = "external"


class ExternalPaymentMethodConfigParam(t.TypedDict):
    """The JSON of :class:`ExternalPaymentMethodConfig` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["external"]
