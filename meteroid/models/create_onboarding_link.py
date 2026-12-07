# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class CreateOnboardingLink(BaseModel):
    """A new onboarding link to make; the body may be left out."""

    redirect_url: str | None | Unset = UNSET
    """Where the onboarding page links back to: an absolute http(s) URL; none when left out."""


class CreateOnboardingLinkParam(t.TypedDict, total=False):
    """The JSON of :class:`CreateOnboardingLink` as a dict, keyed by its JSON names: methods take either."""

    redirect_url: str | None
    """Where the onboarding page links back to: an absolute http(s) URL; none when left out."""
