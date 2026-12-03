# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .online_methods_config import OnlineMethodsConfig, OnlineMethodsConfigParam


@dataclasses.dataclass(kw_only=True)
class OnlinePaymentMethodConfig(BaseModel):
    """The `OnlinePaymentMethodConfig` object."""

    type: t.Literal["online"] = "online"

    config: OnlineMethodsConfig | None = None
    """If None, inherits all online providers from invoicing entity."""


class _OnlinePaymentMethodConfigParamRequired(t.TypedDict):
    type: t.Literal["online"]


class OnlinePaymentMethodConfigParam(
    _OnlinePaymentMethodConfigParamRequired, total=False
):
    """The JSON of :class:`OnlinePaymentMethodConfig` as a dict, keyed by its JSON names: methods take either."""

    config: OnlineMethodsConfig | OnlineMethodsConfigParam | None
    """If None, inherits all online providers from invoicing entity."""
