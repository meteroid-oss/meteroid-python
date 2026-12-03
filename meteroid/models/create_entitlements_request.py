# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .entitlement_spec_request import (
        EntitlementSpecRequest,
        EntitlementSpecRequestParam,
    )


@dataclasses.dataclass(kw_only=True)
class CreateEntitlementsRequest(BaseModel):
    """Entitlements already present on the entity are skipped, so the call can be replayed."""

    entitlements: t.Sequence[EntitlementSpecRequest | EntitlementSpecRequestParam]


class CreateEntitlementsRequestParam(t.TypedDict):
    """The JSON of :class:`CreateEntitlementsRequest` as a dict, keyed by its JSON names: methods take either."""

    entitlements: t.Sequence[EntitlementSpecRequest | EntitlementSpecRequestParam]
