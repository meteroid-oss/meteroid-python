# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .me_instance import MeInstance
    from .me_key import MeKey
    from .me_organization import MeOrganization
    from .me_tenant import MeTenant


@dataclasses.dataclass(kw_only=True)
class Caller(BaseModel):
    """Who the calling credentials are."""

    instance: MeInstance

    key: MeKey

    organization: MeOrganization

    tenant: MeTenant
