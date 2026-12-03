# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CreateOnboardingLinkRequest(BaseModel):
    """The `CreateOnboardingLinkRequest` object."""

    redirect_url: str


class CreateOnboardingLinkRequestParam(t.TypedDict):
    """The JSON of :class:`CreateOnboardingLinkRequest` as a dict, keyed by its JSON names: methods take either."""

    redirect_url: str
