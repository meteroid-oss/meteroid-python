# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .online_method_config import OnlineMethodConfig, OnlineMethodConfigParam


@dataclasses.dataclass(kw_only=True)
class OnlineMethodsConfig(BaseModel):
    """The `OnlineMethodsConfig` object."""

    card: OnlineMethodConfig | None = None

    direct_debit: OnlineMethodConfig | None = None


class OnlineMethodsConfigParam(t.TypedDict, total=False):
    """The JSON of :class:`OnlineMethodsConfig` as a dict, keyed by its JSON names: methods take either."""

    card: OnlineMethodConfig | OnlineMethodConfigParam | None

    direct_debit: OnlineMethodConfig | OnlineMethodConfigParam | None
