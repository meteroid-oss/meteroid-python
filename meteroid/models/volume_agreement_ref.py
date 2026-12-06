# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .volume_agreement_id import VolumeAgreementId


@dataclasses.dataclass(kw_only=True)
class VolumeAgreementRef(BaseModel):
    """The volume agreement a quote's subscription joins on conversion."""

    id: VolumeAgreementId

    name: str
